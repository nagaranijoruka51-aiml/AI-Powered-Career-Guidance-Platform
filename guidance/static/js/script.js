/* ==========================================
   AI Powered Career Guidance Platform
   Modern script.js
========================================== */

/* =========================
Page Loaded
========================= */

document.addEventListener("DOMContentLoaded", function () {

    console.log("AI Career Guidance Platform Loaded Successfully.");

    fadeCards();

    animateProgressBars();

    autoHideAlerts();

});


/* =========================
Form Validation
========================= */

function validateForm(){

    let inputs=document.querySelectorAll("input[required], textarea[required], select[required]");

    for(let i=0;i<inputs.length;i++){

        if(inputs[i].value.trim()==""){

            alert("Please fill all required fields.");

            inputs[i].focus();

            return false;

        }

    }

    return true;

}


/* =========================
Logout Confirmation
========================= */

function confirmLogout(){

    return confirm("Are you sure you want to logout?");

}


/* =========================
Auto Hide Alerts
========================= */

function autoHideAlerts(){

    setTimeout(function(){

        let alerts=document.querySelectorAll(".alert");

        alerts.forEach(function(alert){

            alert.style.transition="0.8s";

            alert.style.opacity="0";

            setTimeout(function(){

                alert.style.display="none";

            },800);

        });

    },5000);

}


/* =========================
Loading Button
========================= */

let forms=document.querySelectorAll("form");

forms.forEach(function(form){

    form.addEventListener("submit",function(){

        let btn=form.querySelector("button[type='submit']");

        if(btn){

            btn.disabled=true;

            btn.innerHTML="Please Wait...";

        }

    });

});


/* =========================
Resume Analyzer Loader
========================= */

let resumeForm=document.querySelector("#resumeForm");

if(resumeForm){

    resumeForm.addEventListener("submit",function(){

        let btn=this.querySelector("button");

        btn.innerHTML="Analyzing Resume...";

    });

}


/* =========================
Progress Bar Animation
========================= */

function animateProgressBars(){

    let bars=document.querySelectorAll(".progress-bar");

    bars.forEach(function(bar){

        let width=bar.style.width;

        bar.style.width="0";

        setTimeout(function(){

            bar.style.transition="1.5s";

            bar.style.width=width;

        },300);

    });

}


/* =========================
Dashboard Card Animation
========================= */

function fadeCards(){

    let cards=document.querySelectorAll(".card");

    cards.forEach(function(card,index){

        card.style.opacity="0";

        card.style.transform="translateY(30px)";

        setTimeout(function(){

            card.style.transition=".6s";

            card.style.opacity="1";

            card.style.transform="translateY(0px)";

        },index*150);

    });

}


/* =========================
Dashboard Hover
========================= */

let dashboard=document.querySelectorAll(".dashboard-card");

dashboard.forEach(function(card){

    card.addEventListener("mouseenter",function(){

        this.style.transform="translateY(-8px) scale(1.03)";

    });

    card.addEventListener("mouseleave",function(){

        this.style.transform="translateY(0px)";

    });

});


/* =========================
Chat Character Counter
========================= */

let chatBox=document.querySelector("textarea[name='question']");

if(chatBox){

    let counter=document.createElement("small");

    counter.style.color="#666";

    counter.style.display="block";

    counter.style.marginTop="8px";

    chatBox.parentNode.appendChild(counter);

    chatBox.addEventListener("keyup",function(){

        counter.innerHTML=this.value.length+" Characters";

    });

}


/* =========================
Assessment Validation
========================= */

let scoreFields=document.querySelectorAll("input[type='number']");

scoreFields.forEach(function(field){

    field.addEventListener("input",function(){

        if(this.value<1){

            this.value=1;

        }

        if(this.value>10){

            this.value=10;

        }

    });

});


/* =========================
Scroll To Top Button
========================= */

let topBtn=document.createElement("button");

topBtn.innerHTML="⬆";

topBtn.id="topButton";

topBtn.style.position="fixed";

topBtn.style.bottom="25px";

topBtn.style.right="25px";

topBtn.style.width="50px";

topBtn.style.height="50px";

topBtn.style.borderRadius="50%";

topBtn.style.border="none";

topBtn.style.background="linear-gradient(45deg,#6a11cb,#2575fc)";

topBtn.style.color="white";

topBtn.style.fontSize="20px";

topBtn.style.cursor="pointer";

topBtn.style.display="none";

topBtn.style.boxShadow="0 5px 15px rgba(0,0,0,.3)";

document.body.appendChild(topBtn);

window.addEventListener("scroll",function(){

    if(window.scrollY>300){

        topBtn.style.display="block";

    }

    else{

        topBtn.style.display="none";

    }

});

topBtn.onclick=function(){

    window.scrollTo({

        top:0,

        behavior:"smooth"

    });

};


/* =========================
Typing Effect
========================= */

let heading=document.querySelector(".typing");

if(heading){

    let text=heading.innerHTML;

    heading.innerHTML="";

    let i=0;

    function type(){

        if(i<text.length){

            heading.innerHTML+=text.charAt(i);

            i++;

            setTimeout(type,60);

        }

    }

    type();

}


/* =========================
Smooth Scrolling
========================= */

document.querySelectorAll("a[href^='#']").forEach(function(anchor){

    anchor.addEventListener("click",function(e){

        e.preventDefault();

        let target=document.querySelector(this.getAttribute("href"));

        if(target){

            target.scrollIntoView({

                behavior:"smooth"

            });

        }

    });

});


/* =========================
Button Ripple Effect
========================= */

document.querySelectorAll(".btn").forEach(function(btn){

    btn.addEventListener("click",function(e){

        let ripple=document.createElement("span");

        let x=e.offsetX;

        let y=e.offsetY;

        ripple.style.position="absolute";

        ripple.style.left=x+"px";

        ripple.style.top=y+"px";

        ripple.style.width="20px";

        ripple.style.height="20px";

        ripple.style.borderRadius="50%";

        ripple.style.background="rgba(255,255,255,.5)";

        ripple.style.transform="scale(0)";

        ripple.style.transition=".5s";

        this.style.position="relative";

        this.style.overflow="hidden";

        this.appendChild(ripple);

        setTimeout(function(){

            ripple.style.transform="scale(12)";

            ripple.style.opacity="0";

        },10);

        setTimeout(function(){

            ripple.remove();

        },500);

    });

});


/* =========================
Console Welcome
========================= */

console.log("Welcome to AI Powered Career Guidance Platform");


/* =========================
End of File
========================= */