import java.io.*;

class Student implements Serializable {

 String name;
int roll;
Student(String name,int roll){
this.name=name;
this.roll=roll;
}
}
class ObjSerial{

  public static void main(String[] args) {
    Student std = new Student("Maheswaraha",0116);
Student s;
    try {
      FileOutputStream fileOut = new FileOutputStream("storeObject.txt");
      ObjectOutputStream out = new ObjectOutputStream(fileOut);
      out.writeObject(std);
      out.close();
      fileOut.close();
      System.out.println("Object serialized");

      // Deserialization process
      FileInputStream fileIn = new FileInputStream("storeObject.txt");
      ObjectInputStream in = new ObjectInputStream(fileIn);
      
      //Deserialization
      s = (Student) in.readObject();
      in.close();
      fileIn.close();

      System.out.println("Deserialized Student...");
    } catch (IOException i) {
      i.printStackTrace();
    } catch (Exception e) {
      System.out.println("Class not found");
      e.printStackTrace();
      return;
    }
  }
}