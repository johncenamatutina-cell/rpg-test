document.addEventListener('DOMContentLoaded', function(){
  const copyBtn = document.getElementById('copy-gen')
  const openBtn = document.getElementById('open-readme')
  const status = document.getElementById('status')
  const cmds = document.getElementById('commands').innerText

  copyBtn.addEventListener('click', async () => {
    try{
      await navigator.clipboard.writeText(cmds)
      status.textContent = 'Copied to clipboard.'
      setTimeout(()=> status.textContent = '', 2500)
    }catch(e){
      status.textContent = 'Copy failed — select and copy manually.'
      setTimeout(()=> status.textContent = '', 2500)
    }
  })

  openBtn.addEventListener('click', () => {
    // try to open README in a new tab if running as static site
    window.open('README.md', '_blank')
  })

  const genBtn = document.getElementById('generate')
  genBtn.addEventListener('click', async () => {
    status.textContent = 'Generating...'
    try{
      const res = await fetch('/generate', {method: 'POST'})
      const data = await res.json()
      if(data.status === 'ok'){
        status.textContent = 'Generated icons.'
        console.log(data.output)
      } else {
        status.textContent = 'Error: ' + (data.message || 'unknown')
      }
    }catch(e){
      status.textContent = 'Request failed.'
    }
    setTimeout(()=> status.textContent = '', 3000)
  })
})
