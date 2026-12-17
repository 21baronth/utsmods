const input = document.querySelector('#search')
const sections = Array.from(document.querySelectorAll('.chapters section'))
const links = document.querySelectorAll('.topics a')
const statusLine = document.querySelector('.contents output')
function filterGuide(){
  const words = input.value.trim().toLowerCase().split(/\s+/)
  let matches = 0
  sections.forEach((section,i)=>{
    const text = section.textContent.toLowerCase()
    const visible = words.every(word=>text.includes(word))
    section.hidden = links[i].hidden = !visible
    if(visible) matches++
  })
  statusLine.textContent = words[0] ? (matches ? matches+' matching topics' : 'No matching topics. Try fewer words.') : ''
}
input.addEventListener('input', filterGuide)
input.addEventListener('input', ()=>{
  if (input.getBoundingClientRect().top < 100 && !matchMedia('(max-width: 760px)').matches)
    document.querySelector('#manual').scrollIntoView()
})
document.querySelector('.chapters').addEventListener('click',e=>{
  if(e.target.closest('a[href^="#"]')){input.value='';filterGuide()}
})
window.addEventListener('hashchange',()=>{
  const target = document.getElementById(location.hash.slice(1))
  if(target?.hidden){ input.value='';filterGuide();target.scrollIntoView() }
})
filterGuide()

const viewer = document.querySelector('.viewer')
if(viewer && viewer.showModal){
  const photos = [...document.querySelectorAll('.frames a')]
  let index = 0
  function showPhoto(i){
    index = (i+photos.length)%photos.length
    const photo = photos[index]
    viewer.querySelector('img').src = photo.href
    viewer.querySelector('img').alt = photo.firstElementChild.alt
    viewer.querySelector('a').href = photo.href
    viewer.querySelector('p').textContent = (index+1)+' / '+photos.length+' · '+photo.nextElementSibling.textContent
  }
  photos.forEach((photo,i)=>photo.addEventListener('click',e=>{
    if(e.ctrlKey || e.shiftKey || e.metaKey || e.altKey) return
    e.preventDefault()
    showPhoto(i)
    viewer.showModal()
  }))
  viewer.querySelector('.prev').onclick=()=>showPhoto(index-1)
  viewer.querySelector('.next').onclick=()=>showPhoto(index+1)
  viewer.querySelector('.close').onclick=()=>viewer.close()
  viewer.addEventListener('keydown',e=>{
    if(e.key==='ArrowLeft')showPhoto(index-1)
    if(e.key==='ArrowRight')showPhoto(index+1)
  })
}
