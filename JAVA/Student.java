public class Student{
  String name;
  int rollno;
  int age;

  void info(){
   System.out.println("Name:"+name);
   System.out.println("Roll Number:"+rollno);
   System.out.println("Age:"+age);
   }

public static void main(String[]args){
   Student student=new Student();
   Student student1=new Student();
    student1.name="Ram";
    student1.rollno=254;
    student1.age=24;

    student.name="Ramesh";
    student.rollno=253;
    student.age=25;

    student.info();
    student1.info();
    }
}




   
