class MyThread extends Thread{
//run() overriding to have thread statement
public void run()
{
Thread t=Thread.currentThread();
System.out.println("Welcome to "+t.getName());
for(int i=0;i<100;i++){
System.out.println(t.getName()+" : "+i );
try{
Thread.sleep(100);
}
catch(InterruptedException e){
System.out.println("Exception found");
}
}
System.out.println("End of "+t.getName());
}
}
//main thread claaed by JVM
public class ThreadMain1
{
public static void main(String arr[])
{
System.out.println("Welcome to mainThread");
MyThread m=new MyThread();
m.start();
MyThread m1=new MyThread();
m1.start();
}
}
