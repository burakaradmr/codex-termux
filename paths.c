#include <dlfcn.h>
#include <fcntl.h>
#include <stdarg.h>
#include <stdio.h>
#include <string.h>
#include <sys/socket.h>
#include <sys/stat.h>
#include <sys/un.h>
#include <unistd.h>
// Translate only the private Codex daemon directory for this Termux UID.
#define REAL(f) ((__typeof__(&f))dlsym(RTLD_NEXT, #f))
static const char *map_path(const char *p, char *buf) {
  const char *root = SOCKET_ROOT;
  size_t n = strlen(root);
  if (p && !strncmp(p, root, n) && (!p[n] || p[n] == '/') &&
      strlen(p) < 4096 - sizeof(LOCAL_DIR)) {
    sprintf(buf, LOCAL_DIR "%s", p + n);
    return buf;
  }
  return p;
}
#define PATH(f, T)                                                             \
  int f(const char *p, T x) {                                                  \
    char b[4096];                                                              \
    return REAL(f)(map_path(p, b), x);                                         \
  }
PATH(mkdir, mode_t)
PATH(chmod, mode_t)
PATH(stat, struct stat *)
PATH(lstat, struct stat *)
int unlink(const char *p) {
  char b[4096];
  return REAL(unlink)(map_path(p, b));
}
int open(const char *p, int flags, ...) {
  char b[4096];
  int m = 0;
  if ((flags & O_CREAT) || (flags & O_TMPFILE) == O_TMPFILE) {
    va_list v;
    va_start(v, flags);
    m = va_arg(v, int);
    va_end(v);
  }
  return REAL(open)(map_path(p, b), flags, m);
}
#define SOCK(f)                                                                \
  int f(int fd, const struct sockaddr *a, socklen_t l) {                       \
    char b[4096];                                                              \
    struct sockaddr_un u = {.sun_family = AF_UNIX};                            \
    if (a && a->sa_family == AF_UNIX && l > 2 && l <= sizeof(u)) {             \
      memcpy(&u, a, l);                                                        \
      if (memchr(u.sun_path, 0, sizeof(u.sun_path)) &&                         \
          map_path(u.sun_path, b) == b && strlen(b) < sizeof(u.sun_path)) {    \
        strcpy(u.sun_path, b);                                                 \
        return REAL(f)(fd, (void *)&u, 3 + strlen(b));                         \
      }                                                                        \
    }                                                                          \
    return REAL(f)(fd, a, l);                                                  \
  }
SOCK(bind)
SOCK(connect)
#include <stdlib.h>
char *realpath(const char *p, char *r) {
  char b[4096];
  return REAL(realpath)(map_path(p, b), r);
}
int rename(const char *p, const char *q) {
  char b[4096], c[4096];
  return REAL(rename)(map_path(p, b), map_path(q, c));
}
int unlinkat(int fd, const char *p, int flags) {
  char b[4096];
  return REAL(unlinkat)(fd, map_path(p, b), flags);
}
int openat(int fd, const char *p, int flags, ...) {
  char b[4096];
  int m = 0;
  if ((flags & O_CREAT) || (flags & O_TMPFILE) == O_TMPFILE) {
    va_list v;
    va_start(v, flags);
    m = va_arg(v, int);
    va_end(v);
  }
  return REAL(openat)(fd, map_path(p, b), flags, m);
}
int symlink(const char *p, const char *q) {
  char b[4096];
  return REAL(symlink)(map_path(p, b), q);
}
// Preserve the logical path when Codex checks its rendezvous symlink.
ssize_t readlink(const char *p, char *out, size_t size) {
  if (!size || size > 4095)
    return REAL(readlink)(p, out, size);
  char raw[4096], v[4096];
  ssize_t n = REAL(readlink)(p, raw, sizeof(raw) - 1);
  if (n < 0)
    return n;
  raw[n] = 0;
  const char *base = LOCAL_DIR "/";
  if (!strncmp(raw, base, strlen(base)) && strlen(raw + strlen(base)) == 64 &&
      !strchr(raw + strlen(base), '/')) {
    n = snprintf(v, sizeof(v), SOCKET_ROOT "/%s", raw + strlen(base));
    memcpy(raw, v, n);
  }
  if ((size_t)n > size)
    n = size;
  memcpy(out, raw, n);
  return n;
}
