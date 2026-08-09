import java.util.Scanner;

public class prog4 {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        System.out.print("Enter the day number of the current month (1-31): ");
        int dayNumber = input.nextInt();
        if (dayNumber < 1 || dayNumber > 31) {
            System.out.println(" enter number bet 1 and 31.");
            return;
        }
        int firstDayOfMonth = 1; 
        int weekDayNumber = (firstDayOfMonth + (dayNumber - 1)) % 7;
        String weekDay;
        switch (weekDayNumber) {
            case 1:
                weekDay = "Monday";
                break;
            case 2:
                weekDay = "Tuesday";
                break;
            case 3:
                weekDay = "Wednesday";
                break;
            case 4:
                weekDay = "Thursday";
                break;
            case 5:
                weekDay = "Friday";
                break;
            case 6:
                weekDay = "Saturday";
                break;
            case 0:
                weekDay = "Sunday";
                break;
            default:
                weekDay = "Invalid";
        }
System.out.println("day number"+dayNumber+"is"+weekDay);
       
    }
}
