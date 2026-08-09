import java.util.*;
public class rect{
int l,b;
void rect(int length,int breadth)
{
      length=l;
      breadth=b;
}
   void area()
   {
    float a;
     a=l*b;
    System.out.println("area:"+a);
   }
    
      void perimeter()
      {
        float p;
         p=2*(l+b);
        System.out.println("perimeter:"+p);
      }
    

public static void main(String[] args) {
    rect r=new rect();
    r.rect(50,9);
    r.area();
    r.perimeter();
}  
}    
   
    



