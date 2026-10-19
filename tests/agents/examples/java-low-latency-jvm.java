import java.util.concurrent.atomic.AtomicLong;
public class Main {
    public static void main(String[] a) throws Exception {
        AtomicLong c = new AtomicLong();
        Thread[] t = new Thread[4];
        for (int i = 0; i < t.length; i++) { t[i] = new Thread(() -> { for (int k = 0; k < 10000; k++) c.incrementAndGet(); }); t[i].start(); }
        for (Thread x : t) x.join();
        if (c.get() != 40000) throw new AssertionError();
        try { Math.addExact(Integer.MAX_VALUE, 1); throw new AssertionError(); } catch (ArithmeticException e) { }
        System.out.println("OK");
    }
}
