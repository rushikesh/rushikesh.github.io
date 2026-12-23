// ==UserScript==
// @name           Boston Big Picture Slideshow
// @description   Enables Slideshow for Boston Big Picture
// @include        http://www.boston.com/bigpicture*
// @include 
// ==/UserScript==

// Add jQuery
var GM_JQ = document.createElement('script');
GM_JQ.src = 'http://jquery.com/src/jquery-latest.js';
GM_JQ.type = 'text/javascript';
document.getElementsByTagName('head')[0].appendChild(GM_JQ);

// Add ColorBox
var colorBox = document.createElement('script');
colorBox.src = 'http://colorpowered.com/colorbox/core/colorbox/jquery.colorbox.js';
colorBox.type = 'text/javascript';
document.getElementsByTagName('head')[0].appendChild(colorBox);
				
// Add ColorBox css
var colorBoxCss= document.createElement('link');
colorBoxCss.href = 'http://colorpowered.com/colorbox/core/example1/colorbox.css';
colorBoxCss.rel = 'stylesheet';
document.getElementsByTagName('head')[0].appendChild(colorBoxCss);
				

// Check if jQuery's loaded
    function GM_wait() {
        if(
			typeof unsafeWindow.jQuery == 'undefined'
		) { window.setTimeout(GM_wait,100); 
		} else {
			$ = unsafeWindow.jQuery; 
			setTimeout(letsJQuery, 5000);
		}
    }
    GM_wait();


    function letsJQuery() {

		function addButton() {
			$("#headL").append('<a href="#" id="slideshow" style="position:relative; float: right; font-size:20px; display:inline; left: 80px; top: -23px;color:blue;">Slideshow</a>');
			$("#slideshow").click(function() {
				startSlideShow();
			});
		}
		
	function addGlobalStyle(css) {
		var head, style;
		head = document.getElementsByTagName('head')[0];
		if (!head) { return; }
		style = document.createElement('style');
		style.type = 'text/css';
		style.innerHTML = css;
		head.appendChild(style);
	}
		
		function startSlideShow(){
		    //if we have already stored the images and captions then just invoke
			if(($('#galleria').length) == 0){
			var imgArr = new Array();
			var captionArr = new Array();
			
			//capture info reg: bigpictures images and text
			//The first image is a lil diff to capture
			$('.bpImageTop').each(function(){
				imgArr.push(($(this).children('a').children('.bpImage')).attr('src'));
				captionArr.push(($(this).children('.bpCaption')).html());
			});
			//rest of the images
			$('.bpBoth').each(function(){
				imgArr.push($(this).children('img').attr('src'));
				captionArr.push($(this).children('.bpCaption').html());
			});
			
			var galleryDiv = document.createElement('div');
			galleryDiv.id = 'galleria';
			galleryDiv.style.display = 'none';
			
			for(i=0;i<imgArr.length;i++){
				var b = document.createElement('a');
				b.title = captionArr[i];
				b.href = imgArr[i];
				b.rel = 'galleria'
				galleryDiv.appendChild(b);
			}
			
			document.body.appendChild(galleryDiv);
			
			
			$("a[rel='galleria']").colorbox({slideshow:true});
			
			//had to adjust title css to accomodate lengthy text
			addGlobalStyle('#cboxTitle { border: 1px; background-color: black; opacity: 0.9;bottom:30px; }');
			}
			//click the element to start slideshow
			$("a[rel='galleria']").click();
		}
		
		addButton();

		}