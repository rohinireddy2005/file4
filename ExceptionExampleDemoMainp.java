//example on exception
public class ExceptionExampleDemoMainp{  
    public static void main(String args[]){
        int k=100;
        int j=0;  
     try{  //throws exception
         
        int data=k/j;  
     }
     catch(ArithmeticException e){//handling exception
        
        System.out.println(e);
       
    } 
    try{
        int a[]=new int[5];  
        a[10]=50;
System.out.println("try block");

    } 
    catch(ArrayIndexOutOfBoundsException e)
    {
        System.out.println(e);
    }try{
        String s=null; 
          int length = s.length(); 
    }
    catch(Exception e){
        System.out.println(e);
    }
    try{ 
        //String n=null; 
        //int length = n.length() ;
        String s="abc";  
int i=Integer.parseInt(s);
    }
    catch(Exception e){
        System.out.println(e);
    }
    finally{
        System.out.println("rest of the code...");  
        System.out.println("end of exception ");
        System.out.println("example on exception handlings");
    }
    System.out.println("succesfully handeled exceptions");
}
  } 
//note:not possible to handle the generated exception (Arithmetic Exception) with a different type of exception class (ArrayIndexOutOfBoundsException).
//catch block must not contain exception
//in try if there is exception at starting statmentit ignores remaining statments or exceptions
// System.out.println(k/(j+2));  //resolving exception
