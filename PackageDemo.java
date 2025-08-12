import main.UserPackage;

public class PackageDemo {
    public static void state() {
        System.out.println("State bird is Parrot");
        System.out.println("State game is Kabbadi");
        System.out.println("State flower is Jasmine");
        System.out.println("State tree is Neem");
        System.out.println("Thank you");
    }

    public static void main(String args[]) {
     UserPackage u=new UserPackage();
        u.national();                     
        PackageDemo.state();              
    }
}
