# Concept demo: isolates share nothing -- messages are copied; sealed hierarchy matched exhaustively.
import multiprocessing as mp
def work(q, out): out.put(sum(q)); q.append(99)  # mutation stays inside the child
if __name__ == "__main__":
    data = [1, 2, 3]; out = mp.Queue()
    p = mp.Process(target=work, args=(data, out)); p.start(); assert out.get(timeout=20) == 6; p.join()
    assert data == [1, 2, 3]
    class Shape: pass
    class Circle(Shape): pass
    class Square(Shape): pass
    def area(s):
        match s:
            case Circle(): return 3
            case Square(): return 4
    assert (area(Circle()), area(Square())) == (3, 4)
    print("OK")
