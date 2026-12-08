package javaPractice;

class Employee {
    private String name;
    private int salary;

    public Employee(String name, int salary) {
        this.name = name;
        this.salary = salary;
    }

    public void display() {
        System.out.println(name + " earns " + salary);
    }

    public String getName() {
        return name;
    }
}

class Box {
    int value;
}

public class Main {

    // static void modify(Box b) {
    //     b.value = 100;
    // }

    static void modify(int x, Box b) {
        x = 50;
        b.value = 100;
        b = new Box();
        b.value = 200;
    }

    public static void main(String[] args) {
        // System.out.println("Hello World");
        // int a = 10;
        // int b = a;
        // b = 20;
        // System.out.println("a = " + a);
        // System.out.println("b = " + b);

        // Box box1 = new Box();
        // box1.value = 10;

        // Box box2 = box1;
        // box2.value = 20;

        // System.out.println("box1.value = " + box1.value);
        // System.out.println("box2.value = " + box2.value);

        // Box box = new Box();
        // box.value = 10;
        // modify(box);
        // System.out.println(box.value);

        // int a = 10;
        // a = modify(a);
        // System.out.println("In side main " + a);

        // int a = 10;
        // Box box = new Box();
        // box.value = 20;
        // modify(a,box);
        // System.out.println("a = " + a);
        // System.out.println("box.value = " + box.value);

        // int a = 10;
        // int b = 10;

        // System.out.println(a==b);

        // Box box1 = new Box();
        // box1.value = 10;

        // Box box2 = new Box();
        // box2.value = 10;

        // System.out.println(box1==box2);
        // System.out.println(box1.equals(box2));

        // String s1 = new String("Java");
        // String s2 = new String("Java");

        // System.out.println(s1 == s2);
        // System.out.println(s1.equals(s2));

        Employee emp = new Employee("Alice", 100000);
        emp.display();

    }
    
}
