// Interações complementares, sem alterar a composição original.
document.addEventListener("click", event => {
 const link = event.target.closest("a[href]");
 if (link && /^https?:/.test(link.href) && new URL(link.href).origin !== location.origin) {
  link.target = "_blank"; link.rel = "noopener noreferrer";
 }
});
