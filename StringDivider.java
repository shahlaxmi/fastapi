                // lab###@@@$$$   // RUNNING CODE

public class StringDivider {
    public static void main(String[] args) {
        String str = "abcdefghijklmnopqrstuvwxyz";
        int n = 5;

        int len = str.length();
        int partSize = len / n;

        if (len % n != 0) {
            System.out.println("String cannot be divided into equal parts.");
            return;
        }

        for (int i = 0; i < len; i += partSize) {
            System.out.println(str.substring(i, i + partSize));
        }
    }
}

    

