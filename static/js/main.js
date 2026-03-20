'use strict';

/* ── Lightbox ─────────────────────────────────────────────── */
const lightbox    = document.getElementById('lightbox');
const lightboxImg = document.getElementById('lightbox-img');
const lightboxClose = document.getElementById('lightbox-close');

function openLightbox(src, alt) {
  if (!lightbox) return;
  lightboxImg.src = src;
  lightboxImg.alt = alt || '';
  lightbox.classList.add('active');
  document.body.style.overflow = 'hidden';
}

function closeLightbox() {
  if (!lightbox) return;
  lightbox.classList.remove('active');
  document.body.style.overflow = '';
  lightboxImg.src = '';
}

if (lightboxClose) {
  lightboxClose.addEventListener('click', closeLightbox);
}

if (lightbox) {
  lightbox.addEventListener('click', function (e) {
    if (e.target === lightbox) closeLightbox();
  });
}

document.addEventListener('keydown', function (e) {
  if (e.key === 'Escape') closeLightbox();
});

/* Photo grid items — open lightbox on click */
document.querySelectorAll('.photo-item[data-full]').forEach(function (item) {
  item.addEventListener('click', function (e) {
    e.preventDefault();
    const img = item.querySelector('img');
    openLightbox(item.dataset.full, img ? img.alt : '');
  });
});

/* Photo detail image — open lightbox on click */
const detailImg = document.getElementById('detail-img');
if (detailImg) {
  detailImg.addEventListener('click', function () {
    openLightbox(detailImg.src, detailImg.alt);
  });
}

/* ── Active nav link ──────────────────────────────────────── */
(function () {
  const path = window.location.pathname;
  document.querySelectorAll('.nav-link').forEach(function (link) {
    const href = link.getAttribute('href');
    if (href && href !== '/' && path.startsWith(href)) {
      link.classList.add('active');
    } else if (href === '/' && path === '/') {
      link.classList.add('active');
    }
  });
})();

/* ── Lazy image fade-in ───────────────────────────────────── */
document.querySelectorAll('img[loading="lazy"]').forEach(function (img) {
  img.style.opacity = '0';
  img.style.transition = 'opacity 0.3s ease';
  if (img.complete) {
    img.style.opacity = '1';
  } else {
    img.addEventListener('load', function () {
      img.style.opacity = '1';
    });
  }
});
