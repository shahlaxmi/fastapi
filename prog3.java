import java.util.Scanner;

public class prog3{
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        System.out.println("enter mrks");
        int m= input.nextInt();
        if(m>90 && m<100)
        {
            System.out.println("0");
        }
        else if(m>80 && m<90)
        {
            System.out.println("E");
            
        }
        else if(m>70 && m<80)
        {
            System.out.println("A");
            
        }
        else if(m>60 && m<70)
        {
            System.out.println("B");
            
        }
        else if(m>50 && m<60)
        {
            System.out.println("C");
            
        }
        else if(m>40 && m<50)
        {
            System.out.println("D");
            
        }
        else if(m<30)
        {
            System.out.println("FAIL");
            
        }
        else if(m<0 && m>100)
        {
            System.out.println("DEFAULT");
            
        }
    


    }
}



