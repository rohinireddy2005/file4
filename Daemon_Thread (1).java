class Thread1 extends Thread{
    public void run(){
        try{
            for(int u=1;u<=5;u++){
                System.out.println(Thread.currentThread().getName()+" 5 * "+u+" = "+(5*u));
                sleep(100);
            }
        }
        catch(Exception e){
            System.out.println(e.getMessage());
        }
    }
}
class Thread2 extends Thread{
    public void run(){
        try{
            for(int u=1;u<=5;u++){
                System.out.println(Thread.currentThread().getName()+" 10 * "+u+" = "+(10*u));
                sleep(100);
            }
        }
        catch(Exception m){
            System.out.println(m.getMessage());
        }
    }
}
class Daemon_Thread{
    public static void main(String amu[]){
        Thread1 t1 = new Thread1();
        Thread2 t2 = new Thread2();
        t1.setDaemon(true);
        if(t1.isDaemon()){
            System.out.println(t1.getName()+" is a Daemon");
        }
        else{
            System.out.println(t1.getName()+" is not Daemon");
        }
        t1.setPriority(Thread.MAX_PRIORITY);
        t2.setPriority(5);
        System.out.println(t1.getName()+" Priority of first Thread  : "+t1.getPriority());
        System.out.println(t2.getName()+" Priority of second Thread : "+t2.getPriority());
        t1.start();
        t2.start();
    }
}