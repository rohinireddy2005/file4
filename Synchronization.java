//sharable resource 
class Resource{
    synchronized void printTable(int n){
        for(int u=1;u<=10;u++){
            System.out.println(u+" * "+n+" = "+(u*n));
            try{
                Thread.sleep(200);
            }
            catch(Throwable e){
                System.out.println(e);
            }
        }
    }
}
class Mythread extends Thread{
    Resource t1;
    Mythread(Resource t1){
        this.t1=t1;
    }
    public void run(){
        t1.printTable(10);
    }
}
class Mythread1 extends Thread{
    Resource t2;
    Mythread1(Resource t2){
        this.t2=t2;
    }
    public void run(){
        t2.printTable(5);
    }
}
class MutexDemo{
    public static void main(String arr[]){
        Resource r=new Resource();
        Mythread m1=new Mythread(r);
        Mythread1 m2 = new Mythread1(r);
        m1.start();
        m2.start();
    }

}