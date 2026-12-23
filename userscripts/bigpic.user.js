// ==UserScript==
// @name           Boston Big Picture Slideshow
// @description   Enables Slideshow for Boston Big Picture
// @match        http://www.boston.com/bigpicture*
// ==/UserScript==

function addJQuery(callback) {

  var script = document.createElement("script");
  script.setAttribute("src", "http://jquery.com/src/jquery-latest.js");
  script.addEventListener('load', function() {
  
  	  // Add ColorBox
	var colorBox = document.createElement('script');
	colorBox.src = 'http://colorpowered.com/colorbox/core/colorbox/jquery.colorbox.js';
	colorBox.type = 'text/javascript';
	colorBox.addEventListener('load', function() {

	}, false);
	document.getElementsByTagName('head')[0].appendChild(colorBox);

    var script = document.createElement("script");
    script.textContent = "(" + callback.toString() + ")();";
    document.body.appendChild(script);
  }, false);
  document.getElementsByTagName('head')[0].appendChild(script);
  
			
	// Add ColorBox css
	var colorBoxCss= document.createElement('link');
	colorBoxCss.href = 'http://colorpowered.com/colorbox/core/example1/colorbox.css';
	colorBoxCss.rel = 'stylesheet';
	colorBoxCss.addEventListener('load', function() {
	  alert('ha colorbox css');
	}, false);
	document.getElementsByTagName('head')[0].appendChild(colorBoxCss);
  
  
}				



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
addJQuery(letsJQuery);