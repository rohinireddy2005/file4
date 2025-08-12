package packageDemo;
class MainDemoPackage{
public void display(){
System.out.println("example on concept of packages");
System.out.println("example for packages-same package non sub-classes.");
}
public static void main(String args[])
{
Multiply m1=new Multiply();
m1.mult8();
m1.mult2();
MainDemoPackage m2=new  MainDemoPackage();
m2.display();
}
}
