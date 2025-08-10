(function() {
    const wrapper = document.querySelector('.card-scroll-wrapper');
    const cardContainer = document.querySelector('.auto-scroll');
    
    cardContainer.innerHTML += cardContainer.innerHTML;
    
    let scrollAmount = 0;
    const card = document.querySelector('.scroll-card');
    const cardWidth = card.offsetWidth + 16; 
    const scrollStep = cardWidth * 1; 

    function scrollCards() {
      scrollAmount += scrollStep;
      if (scrollAmount >= cardContainer.scrollWidth) {
        scrollAmount = 0;
        wrapper.scrollLeft = cardContainer.scrollWidth / 2;
      }
      wrapper.scrollTo({ left: scrollAmount, behavior: 'smooth' });
    }
    setInterval(scrollCards, 5000);

    let isDown = false, startX, initialScrollLeft;
    wrapper.addEventListener('mousedown', (e) => {
      isDown = true;
      startX = e.pageX - wrapper.offsetLeft;
      initialScrollLeft = wrapper.scrollLeft;
    });
    wrapper.addEventListener('mouseleave', () => {
      isDown = false;
    });
    wrapper.addEventListener('mouseup', () => {
      isDown = false;
    });
    wrapper.addEventListener('mousemove', (e) => {
      if (!isDown) return;
      e.preventDefault();
      const x = e.pageX - wrapper.offsetLeft;
      const walk = (x - startX) * 1; 
      wrapper.scrollLeft = initialScrollLeft - walk;
    });
})();
