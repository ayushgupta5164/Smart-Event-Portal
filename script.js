let events=[];
let bookings=JSON.parse(localStorage.getItem("bookings"))||[];

async function loadEvents(){
try{
const response=await fetch("events.json");
events=await response.json();
displayEvents(events);
updateStats();
}catch(error){
console.error("Error loading events:",error);
}
}

function displayEvents(data){
const container=document.getElementById("eventContainer");
container.innerHTML="";
if(data.length===0){
container.innerHTML="<h2 style='text-align:center;width:100%;'>No Events Found</h2>";
return;
}
data.forEach(event=>{
container.innerHTML+=`
<div class="event-card">
<img src="${event.image}" alt="${event.name}">
<div class="event-content">
<h3>${event.name}</h3>
<p><i class="fa-solid fa-location-dot"></i> ${event.location}</p>
<p><i class="fa-solid fa-calendar-days"></i> ${event.date}</p>
<p><i class="fa-solid fa-ticket"></i> ₹${event.price}</p>
<button onclick="bookTicket(${event.id})">Book Now</button>
</div>
</div>
`;
});
}

function searchEvent(){
const keyword=document.getElementById("search").value.toLowerCase();
const filtered=events.filter(event=>
event.name.toLowerCase().includes(keyword)||
event.location.toLowerCase().includes(keyword)
);
displayEvents(filtered);
}

function bookTicket(id){
const event=events.find(e=>e.id===id);
if(!event)return;

const alreadyBooked=bookings.some(e=>e.id===id);

if(alreadyBooked){
alert("You have already booked this event.");
return;
}

bookings.push(event);

localStorage.setItem("bookings",JSON.stringify(bookings));

loadBookings();

updateStats();

alert("Ticket Booked Successfully!");
}

function loadBookings(){
const history=document.getElementById("bookingHistory");

history.innerHTML="";

if(bookings.length===0){
history.innerHTML="<p class='empty-booking'>No bookings available.</p>";
return;
}

bookings.forEach(event=>{

history.innerHTML+=`
<div class="booking-card">
<h3>${event.name}</h3>
<p><strong>Location:</strong> ${event.location}</p>
<p><strong>Date:</strong> ${event.date}</p>
<p><strong>Price:</strong> ₹${event.price}</p>
</div>
`;

});

}

function updateStats(){

document.getElementById("totalEvents").innerText=events.length;

document.getElementById("totalBookings").innerText=bookings.length;

}

function openAdmin(){
document.getElementById("adminModal").style.display="block";
}

function closeAdmin(){
document.getElementById("adminModal").style.display="none";
document.getElementById("adminDashboard").style.display="none";
document.getElementById("username").value="";
document.getElementById("password").value="";
}

window.onclick=function(e){
const modal=document.getElementById("adminModal");
if(e.target===modal){
closeAdmin();
}
}

function login(){
const user=document.getElementById("username").value;
const pass=document.getElementById("password").value;

if(user==="admin"&&pass==="admin123"){
document.getElementById("adminDashboard").style.display="block";
showAdminEvents();
alert("Login Successful");
}else{
alert("Invalid Username or Password");
}
}

function addEventForm(){

const name=document.getElementById("eventName").value.trim();
const location=document.getElementById("eventLocation").value.trim();
const date=document.getElementById("eventDate").value;
const price=document.getElementById("eventPrice").value;
let image=document.getElementById("eventImage").value.trim();

if(name===""||location===""||date===""||price===""){
alert("Please fill all fields.");
return;
}

if(image===""){
image="https://images.unsplash.com/photo-1511578314322-379afb476865?w=900";
}

events.push({
id:Date.now(),
name:name,
location:location,
date:date,
price:price,
image:image
});

displayEvents(events);
updateStats();
showAdminEvents();

document.getElementById("eventName").value="";
document.getElementById("eventLocation").value="";
document.getElementById("eventDate").value="";
document.getElementById("eventPrice").value="";
document.getElementById("eventImage").value="";

alert("Event Added Successfully");
}

function showAdminEvents(){

const container=document.getElementById("adminEvents");

container.innerHTML="";

events.forEach(event=>{

container.innerHTML+=`
<div class="admin-event">

<span>${event.name}</span>

<button class="delete-btn" onclick="deleteEvent(${event.id})">
Delete
</button>

</div>
`;

});

}

function deleteEvent(id){

if(!confirm("Delete this event?")){
return;
}

events=events.filter(event=>event.id!==id);

displayEvents(events);

showAdminEvents();

updateStats();

alert("Event Deleted");

}

function toggleDarkMode(){

document.body.classList.toggle("dark");

if(document.body.classList.contains("dark")){
localStorage.setItem("theme","dark");
}else{
localStorage.setItem("theme","light");
}

}

if(localStorage.getItem("theme")==="dark"){
document.body.classList.add("dark");
}

const topBtn=document.getElementById("topBtn");

window.onscroll=function(){

if(document.documentElement.scrollTop>300){
topBtn.style.display="block";
}else{
topBtn.style.display="none";
}

};

function scrollToTop(){
window.scrollTo({
top:0,
behavior:"smooth"
});
}

loadEvents();
loadBookings();
updateStats();

