function book() { let name = prompt("Enter your name:"); let doctor = prompt("Which Doctor do you want to meet? (Heart/Child/General)");
    if (name) {
        alert("Thank you " + name + "! Your Appointment with "+ doctor + "Doctor has been booked.");
    } else {
        alert("Please enter your name first!");
    }
}
