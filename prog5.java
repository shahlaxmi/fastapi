import java.util.Scanner;

public class prog5 {
    public static void main(String[] args) {
        Scanner input =new Scanner(System.in);
        System.out.println("enter no");
        int n=input.nextInt();
        int num=n;
        int rev=0;
        while(n>0)
        {
            int nb=n%10;
            rev=rev*10+nb;
            n=n/10;
        } 
        if(num==rev)
        {
            System.out.println("palindrome");
        }
        else
        {
            System.out.println("not palindrome");
        }
    }
    
}
