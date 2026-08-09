// Java program to create a Rectangle class with methods to calculate area and perimeter
class Rectangle {
    private double length;
    private double breadth;

    // Constructor to initialize length and breadth
    public Rectangle(double length, double breadth) {
        this.length = length;
        this.breadth = breadth;
    }

    // Method to calculate and print the area of the rectangle
    public void printArea() {
        double area = length * breadth;
        System.out.println("Area of the rectangle: " + area);
    }

    // Method to calculate and print the perimeter of the rectangle
    public void printPerimeter() {
        double perimeter = 2 * (length + breadth);
        System.out.println("Perimeter of the rectangle: " + perimeter);
    }
}

public class area {
    public static void main(String[] args) {
        // Creating an instance of Rectangle with specific dimensions
        Rectangle rect = new Rectangle(5.0, 3.0);

        // Printing the area and perimeter of the rectangle
        rect.printArea();
        rect.printPerimeter();
    }
}
