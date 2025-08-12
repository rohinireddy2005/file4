class Myclass extends Thread{
    public void run(){
        for(int i=1;i<=10;i++){
            System.out.println(Thread.currentThread().getName()+": 5 * "+i+"= "+(5*i));
        }
    }
}
class Myclass1 extends Thread{
    public void run(){
        for(int i=1;i<=10;i++){
            System.out.println(Thread.currentThread().getName()+": 7 * "+i+"= "+(7*i));
        }
    }
}
public class ThreadControl{
public static void main(String arr[]){
Myclass t1=new Myclass();
Myclass1 t2=new Myclass1();
System.out.println(t1.getName()+":"+t1.getPriority());
System.out.println(t2.getName()+":"+t2.getPriority());
t1.start();
t2.start();
  }
}