import java.util.Scanner;

public class box{
    public static void main(String[] args) {
        Scanner input =new Scanner(System.in);
        System.out.println("enter l,b,h");
        int l=input.nextInt();
        int b=input.nextInt();
        int h=input.nextInt();
        int v=l*b*h;
        
        System.out.println("volume"+v);

        
    }
}
