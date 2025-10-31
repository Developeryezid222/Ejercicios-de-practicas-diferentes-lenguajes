public class Fiboonaci{

    public static void main(String[] args) {
        int n = 11; 
        int a = 0;
        int b = 1;

        System.out.print("Fibonacci Series: ");
        for (int i = 0; i <= n; i++) {
            System.out.println(a + " ");
            int next = a + b;
            a = b;
            b = next;
        }
    }
}
// This program prints the first 10 numbers in the Fibonacci series.