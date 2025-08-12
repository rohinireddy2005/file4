public class BuiltInExceptionDemo{  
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
      
        System.out.println("builtin exception");
    }
    System.out.println("end of exception");
}
  } 