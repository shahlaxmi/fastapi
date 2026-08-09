import java.util.Scanner;

public class leapyr {
    public static void main(String[] args) {
        System.out.println("enter any year");
         Scanner sc=new Scanner(System.in);
        int n=sc.nextInt();
        if(((n%100) !=0 && n%4==0) || (n%400==0)){
            System.out.println("leap year");
        } 
        else{
            System.out.println("not leap year");
        }
    }
    
}
