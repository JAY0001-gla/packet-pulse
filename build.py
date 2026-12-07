from pathlib import Path
import base64
p=Path(__file__).resolve().parent
h=(p/'index.html').read_text(); css=(p/'src/style.css').read_text()
css=css.replace("../assets/operator.webp", "data:image/webp;base64,"+base64.b64encode((p/"assets/operator.webp").read_bytes()).decode())
modules=[]
for name in ['vlan','service-codecs','iot-codecs','noc-codecs','capture','udp','tcp','performance','services','applications','wireless','foundations','link-foundations','architecture','global','security','backbone','cloud','iot','noc','terminal','journey','learning','analyzer-ui','udp-ui','tcp-ui','performance-ui','services-ui','applications-ui','wireless-ui','foundations-ui','architecture-ui','routing-ui','global-ui','security-ui','backbone-ui','cloud-ui','iot-ui','noc-ui','terminal-ui','journey-ui','learning-ui','experience-ui','app']:
    modules.append('\n'.join(line for line in (p/f'src/{name}.mjs').read_text().splitlines() if not line.startswith('import ')).replace('export ',''))
h=h.replace('<link rel="stylesheet" href="src/style.css">','<style>'+css+'</style>').replace('<script type="module" src="src/app.mjs"></script>','<script type="module">'+'\n'.join(modules)+'</script>')
(p/'standalone.html').write_text(h)
