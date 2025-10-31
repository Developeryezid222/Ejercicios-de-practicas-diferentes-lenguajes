

public class Main {
    public static void main (String[] args) {
        int edad = 8;
        String movieClassification = "R18";
        
        boolean isRestricted = movieClassification.contains("R");

        if(!isRestricted) {
            System.out.println("Puedes ver la pelicula:");

        }else if (edad > 17){
            System.out.print("No puedes ver la pelicula");

        }else {
            System.out.println("No puedes ver la pelicula");
        }
            
        

    }
}   