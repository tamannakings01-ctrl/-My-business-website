<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Pariwar Collection</title>

<style>
*{
margin:0;
padding:0;
box-sizing:border-box;
font-family:Arial,sans-serif;
}

body{
background:#faf7f4;
}

header{
background:#6d0022;
color:white;
padding:15px;
text-align:center;
position:sticky;
top:0;
z-index:1000;
}

nav{
margin-top:10px;
}

nav a{
color:white;
text-decoration:none;
margin:10px;
font-weight:bold;
}

.hero{
padding:80px 20px;
text-align:center;
background:linear-gradient(rgba(0,0,0,.4),rgba(0,0,0,.4)),
url('https://images.unsplash.com/photo-1529139574466-a303027c1d8b?w=1200');
background-size:cover;
color:white;
}

.hero h1{
font-size:50px;
}

.hero p{
font-size:20px;
margin:15px 0;
}

.btn{
background:#fff;
color:#6d0022;
padding:12px 25px;
text-decoration:none;
border-radius:8px;
font-weight:bold;
display:inline-block;
}

.section-title{
text-align:center;
margin:40px 0 20px;
font-size:32px;
color:#6d0022;
}

.products{
display:grid;
grid-template-columns:repeat(auto-fit,minmax(250px,1fr));
gap:20px;
padding:20px;
}

.card{
background:white;
border-radius:15px;
overflow:hidden;
box-shadow:0 5px 15px rgba(0,0,0,.15);
transition:.3s;
}

.card:hover{
transform:translateY(-8px);
}

.card img{
width:100%;
height:300px;
object-fit:cover;
}

.card-content{
padding:15px;
}

.price{
color:#c70039;
font-size:22px;
font-weight:bold;
}

.size{
margin-top:8px;
}

.whatsapp-btn{
display:block;
background:#25D366;
color:white;
text-align:center;
padding:10px;
text-decoration:none;
margin-top:10px;
border-radius:6px;
}

.about,
.contact{
padding:40px 20px;
text-align:center;
}

footer{
background:black;
color:white;
padding:20px;
text-align:center;
margin-top:30px;
}
</style>
</head>
<body>

<header>
<h2>Pariwar Collection</h2>
<p>Only Women Cotton Collection</p>

<nav>
<a href="#home">Home</a>
<a href="#products">Products</a>
<a href="#about">About</a>
<a href="#contact">Contact</a>
</nav>
</header>

<section class="hero" id="home">
<h1>Pariwar Collection</h1>
<p>Premium Women Cotton Kurtis</p>

<a class="btn"
href="https://wa.me/917052284308">
WhatsApp Order
</a>
</section>

<h2 class="section-title" id="products">
Our Cotton Collection
</h2>

<div class="products" id="productGrid"></div>

<section class="about" id="about">
<h2>About Us</h2>
<p>
Pariwar Collection specializes in stylish,
comfortable and premium quality women cotton clothing.
Available sizes: M, L, XL, XXL.
</p>
</section>

<section class="contact" id="contact">
<h2>Contact Us</h2>

<p><b>Phone:</b> 7052284308</p>
<p><b>Email:</b> pariwarcollectioncbr25@gmail.com</p>

<br>

<a class="btn"
href="https://maps.app.goo.gl/iurGtud9LpgJCcZb9">
View Location
</a>

<br><br>

<a class="btn"
href="https://www.instagram.com/pari.warcollection">
Instagram
</a>
</section>

<footer>
© 2025 Pariwar Collection
</footer>

<script>

const products = [];

<script>

const products = [

{
name:"Red Floral Cotton Kurti Set",
price:1499,
image:"images/red-kurti.jpg"
},

{
name:"Green Embroidered Cotton Kurti Set",
price:1599,
image:"images/green-kurti.jpg"
},

{
name:"White Printed Cotton Kurti",
price:1299,
image:"images/white-kurti.jpg"
}

];

const grid = document.getElementById("productGrid");

products.forEach(product=>{

grid.innerHTML += `
<div class="card">

<img src="${product.image}" alt="${product.name}">

<div class="card-content">

<h3>${product.name}</h3>

<div class="price">₹${product.price}</div>

<div class="size">
All Sizes Available: M | L | XL | XXL
</div>

<a class="whatsapp-btn"
href="https://wa.me/917052284308?text=I%20want%20to%20order%20${encodeURIComponent(product.name)}">
Order on WhatsApp
</a>

</div>

</div>
`;

});

</script>

<section class="contact" id="signup">

<h2>Create Account</h2>

<form>

<input type="text"
placeholder="Full Name"
required
style="padding:12px;width:300px;margin:10px;border:1px solid #ccc;border-radius:5px;"><br>

<input type="email"
placeholder="Email Address"
required
style="padding:12px;width:300px;margin:10px;border:1px solid #ccc;border-radius:5px;"><br>

<input type="password"
placeholder="Password"
required
style="padding:12px;width:300px;margin:10px;border:1px solid #ccc;border-radius:5px;"><br>

<button type="submit"
style="background:#6d0022;color:white;padding:12px 25px;border:none;border-radius:5px;">
Sign Up </button>

</form>

</section>{

let price = 1199 + (i*15);

if(price > 1999){
price = 1999;
}

products.push({
name:"Women Cotton Kurti "+i,
price:price,
image:"https://images.unsplash.com/photo-1496747611176-843222e1e57c?w=600"
});

}

const grid = document.getElementById("productGrid");

products.forEach(product=>{

grid.innerHTML += `
<div class="card">

<img src="${product.image}">

<div class="card-content">

<h3>${product.name}</h3>

<div class="price">
₹${product.price}
</div>

<div class="size">
Size: M | L | XL | XXL
</div>

<a class="whatsapp-btn"
href="https://wa.me/917052284308?text=I%20want%20to%20order%20${encodeURIComponent(product.name)}">
Order on WhatsApp
</a>

</div>

</div>
`;

});

</script>

</body>
</html>
