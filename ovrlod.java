import java.util.*;
public class ovrlod {
    void overload()
     {
        void display()
        {
            System.out.println("in super class");
        }
     
    class ovr extends ovrlod
    {
    void display()
    {
        System.out.println("in sub class");
    }
    }
    class compute{
        public static void main(String[] args)
         {
            ovr o1=new ovr();
            o1.display();
           
        }
         o1.super.display();
      }

      
        
    }   
    
}
