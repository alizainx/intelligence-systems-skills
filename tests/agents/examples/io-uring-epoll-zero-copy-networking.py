# Concept demo (real kernel): epoll edge-triggered readiness on a socketpair -- must drain until EAGAIN.
import select, socket
a, b = socket.socketpair(); a.setblocking(False); b.setblocking(False)
ep = select.epoll(); ep.register(a.fileno(), select.EPOLLIN | select.EPOLLET)
b.send(b"x" * 100)
assert ep.poll(1)[0][0] == a.fileno()
got = a.recv(10)                                    # partial read: edge already consumed
assert ep.poll(0.05) == []                          # ET does not re-fire -> the drain-until-EAGAIN rule
total = len(got)
while True:
    try: total += len(a.recv(4096))
    except BlockingIOError: break
assert total == 100
print("OK")
