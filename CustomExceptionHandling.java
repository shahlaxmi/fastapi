import java.util.Scanner;

public class Areacircle {
    public static void main(String[] args) {
        Scanner sc =new Scanner(System.in);
        System.out.println("enter radi");
        int r=sc.nextInt();
        float a;
        System.out.println("area:"+3.14*r*r);
        
    }
    
}




class BlankCharacterException extends Exception {
    public BlankCharacterException(String message) {
        super(message);
    }
}

public class CustomExceptionHandling {
    public static void main(String[] args) {
        try {
            char inputChar = ' '; // You can change this to test different cases.

            if (inputChar == ' ') {
                throw new BlankCharacterException("Blank Character Entered!");
            } else if (Character.isUpperCase(inputChar)) {
                inputChar = Character.toLowerCase(inputChar);
                System.out.println("Converted to lowercase: " + inputChar);
            } else {
                System.out.println("Entered character: " + inputChar);
            }
        } catch (BlankCharacterException e) {
            System.out.println("Exception Caught: " + e.getMessage());
        }
    }
}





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
