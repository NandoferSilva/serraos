/* Só para a VM, cujo núcleo não tem o adaptador virtual (hci_vhci): quem abre /dev/rfkill recebe um soquete do rfkfalso.py,
   que fala o mesmo formato. Com isso o Plasma vê um adaptador coerente com o serviço org.bluez de faz de conta. */
#define _GNU_SOURCE
#include <dlfcn.h>
#include <fcntl.h>
#include <stdarg.h>
#include <string.h>
#include <sys/socket.h>
#include <sys/un.h>
#include <unistd.h>
static int falso(void)
{
    int s = socket(AF_UNIX, SOCK_SEQPACKET | SOCK_CLOEXEC, 0);
    struct sockaddr_un a = {.sun_family = AF_UNIX, .sun_path = "/run/rfkfalso"};
    if (s >= 0 && connect(s, (struct sockaddr *)&a, sizeof a)) { close(s); s = -1; }
    return s;
}
#define ABRE(nome) int nome(const char *p, int f, ...) { \
    if (p && !strcmp(p, "/dev/rfkill")) return falso(); \
    static int (*real)(const char *, int, ...); if (!real) real = dlsym(RTLD_NEXT, #nome); \
    va_list l; va_start(l, f); int m = va_arg(l, int); va_end(l); return real(p, f, m); }
#define ABRE2(nome) int nome(const char *p, int f) { \
    if (p && !strcmp(p, "/dev/rfkill")) return falso(); \
    static int (*real)(const char *, int); if (!real) real = dlsym(RTLD_NEXT, #nome); return real(p, f); }
ABRE(open) ABRE(open64) ABRE2(__open_2) ABRE2(__open64_2)
