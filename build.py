"""Build the static INDSRO website with Python 3.9+ and the standard library."""
from html import escape
from pathlib import Path
import json
from prepare_marks import root

OUT = root / 'dist'
ROUTES = {}
DOMAIN = [('Land','/land/'),('Air','/air/'),('Sea','/sea/')]
MAIN = [('Research','/research/'),('Engineering','/defence-technologies/'),('Manufacturing','/manufacturing/'),('Company','/about-us/')]
LOGO = '<a class="brand" href="/" aria-label="INDSRO home"><img src="/assets/logo-white.svg" alt="INDSRO" width="595" height="137"></a>'
PLUS = '<span class="plus" aria-hidden="true"></span>'

def link(label, url, cls='link'):
    return f'<a class="{cls}" href="{url}">{escape(label)}</a>'

def label(s):
    return f'<p class="label">{escape(s)}</p>'

def header(route, section):
    def links(items):
        out = ''
        for name, path in items:
            current = ' aria-current="page"' if path == route else (' aria-current="true"' if name == section else '')
            out += f'<a href="{path}"{current}>{name}</a>'
        return out
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="bar">
  {LOGO}
  <nav class="desktop" aria-label="Main">
    <details class="nav-domains"><summary>Domains{PLUS}</summary>
      <div class="dropdown">{links(DOMAIN)}</div>
    </details>
    {links(MAIN)}
  </nav>
  <button class="menu-toggle" aria-label="Open navigation" aria-haspopup="dialog" aria-controls="navigation"><span></span><span></span></button>
</header>
<dialog id="navigation" class="mobile-menu" aria-label="Navigation">
  <div class="menu-bar">{LOGO}<button class="menu-close" aria-label="Close navigation" autofocus>Close <span aria-hidden="true">×</span></button></div>
  <nav aria-label="Mobile"><div>{links(DOMAIN)}</div><div>{links(MAIN)}</div></nav>
</dialog>'''

def footer():
    groups = [
        ('Domains',DOMAIN),
        ('Capabilities',MAIN[:3]+[('Industrial network','/industrial-network/')]),
        ('Company',[('About INDSRO','/about-us/'),('Leadership','/leadership/'),('Vision 2029','/vision-2029/'),('Newsroom','/newsroom/')]),
        ('Research',[('Innovation Centre','/innovation-centre/'),('Publications','/publications/'),('Students','/students/')])]
    nav = ''.join(f'<nav aria-label="Footer {name}">{label(name)}'+''.join(link(*item,cls='plain') for item in items)+'</nav>' for name,items in groups)
    return f'''<footer><div class="footer-main">{LOGO}{nav}</div>
  <div class="fineprint"><span>© 2026 INDSRO Defence and Aerospace Technologies Pvt. Ltd.</span>
  <nav aria-label="Site information"><a href="/privacy/">Privacy</a><a href="/terms/">Terms</a><a href="/credits/">Image credits</a></nav>
  <span>Pune, India</span></div></footer>'''

def page(route, title, desc, body, section='', photo=''):
    folder = OUT / route.strip('/')
    folder.mkdir(parents=True,exist_ok=True)
    ROUTES[route] = title
    preload = f'<link rel="preload" as="image" href="/assets/{photo}">' if photo else ''
    markup = f'''<!doctype html>
<html lang="en-IN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>{escape(title)} | INDSRO</title>
  <meta name="description" content="{escape(desc)}">
  <meta name="theme-color" content="#010101">
  <meta name="robots" content="noindex,nofollow">
  <link rel="icon" type="image/svg+xml" href="/assets/favicon.svg">
  {preload}
  <link rel="stylesheet" href="/assets/site.css">
  <script defer src="/assets/site.js"></script>
</head>
<body>
{header(route,section)}
<main id="main">
{body}
</main>
{footer()}
</body>
</html>'''
    (folder / 'index.html').write_text(markup, encoding='utf-8')

def image(file,description):
    return f'<img class="photo" fetchpriority="high" src="/assets/{file}" alt="{escape(description)}">'

def intro(group,title,copy,action=None):
    return f'''<section class="intro block">{label(group)}<h1>{title}</h1>
    <div class="intro-line"><p class="lead">{copy}</p>{link(*action) if action else ''}</div></section>'''

def banner(file,alt,tag,title,cls):
    return f'''<section class="banner {cls}">{image(file,alt)}<div>{label(tag)}<h1>{title}</h1></div></section>'''

def split(tag,title,content,theme='paper',anchor=''):
    key = f' id="{anchor}"' if anchor else ''
    return f'''<section class="block split {theme}"{key}>
    <div>{label(tag)}<h2>{title}</h2></div><div class="copy">{content}</div></section>'''

def entries(items):
    return '<dl class="entries">'+''.join(f'<div><dt>{name}</dt><dd>{description}</dd></div>' for name,description in items)+'</dl>'

def disclosures(items):
    return '<div class="items">'+''.join(f'''<details id="{key}"><summary>{name}{PLUS}</summary><div class="answer"><p>{copy}</p>{extra}</div></details>''' for key,name,copy,extra in items)+'</div>'

def related(*items,tag='Explore'):
    return f'<nav class="related" aria-label="{tag}">{label(tag)}<div>'+''.join(link(*item,cls='large-link') for item in items)+'</div></nav>'

def domain_list():
    blurbs = [
        'Vehicle components, electronics and communications for ground platforms.',
        'Ground power, battery charging and electronic assemblies for aviation.',
        'Marine electronics and research into energy storage for naval use.']
    rows = ''.join(f'''<a class="row" id="{name.lower()}" href="{url}"><h3>{name}</h3><p>{text}</p><span>Explore {name}</span></a>''' for (name,url),text in zip(DOMAIN,blurbs))
    return f'''<section class="block domains" id="domains"><h2 class="label">Domains</h2>{rows}</section>'''

home = f'''<section class="hero">
  {image('robotics.webp','Illustration of a research rover crossing a mountain valley')}
  <div class="eyeline">{label('Defence & aerospace')}{label('Pune, India')}</div>
  <h1>Engineered<br>in India.</h1>
  <div class="baseline"><p>INDSRO brings research, engineering and manufacturing together for India’s defence and aerospace programmes.</p>
    {link('Explore our domains','#domains')}</div>
</section>'''
home += domain_list()
home += split('Capabilities','From research<br>to production.',f'''
<div class="features" id="capabilities">
  <a href="/research/"><h3>Research</h3><p>Our scientists study materials, intelligent systems, energy storage and bioengineering.</p></a>
  <a href="/defence-technologies/"><h3>Engineering</h3><p>Our engineers design and test prototypes for mechanical and electronic systems.</p></a>
  <a href="/manufacturing/"><h3>Manufacturing</h3><p>Eight associated companies make parts and assemblies in India, from forgings to power electronics.</p></a>
</div>''',anchor='approach')
home += split('Company','INDSRO',f'''<p class="lead">Our consortium connects research teams with manufacturers in Baddi, Sonipat and the Pune region.</p>
<p>Together, the companies bring more than 35 years of experience working with the Indian Armed Forces, defence organisations and research institutions.</p>
<div class="actions">{link('About INDSRO','/about-us/')}{link('Industrial network','/industrial-network/')}</div>''','dark','company')
page('/','Defence and aerospace engineering','INDSRO connects applied research, engineering and manufacturing in India across land, air and sea.',home,photo='robotics.webp')

page('/land-air-sea/','Land, Air and Sea','Explore INDSRO’s three domains.',intro('INDSRO','Land, Air and Sea','Our engineering teams and manufacturing companies work across three domains. Both the technology and the operating environment change with each one.')+domain_list()+related(*MAIN[:3]))

DOMAINS = [
    ('Land','Ground platforms','robotics.webp','Illustration of a research rover in mountainous terrain',
     'Engineering for ground vehicles.','Our group makes precision parts for tracked and wheeled vehicles. Our electronics teams also work on communications and embedded systems.',
     [('Mechanical engineering','Machining, forming and assembly for vehicle programmes.'),('Rubber and composites','Moulded rubber products, seals and bonded metal–rubber parts.'),('Electronics','Electronic assemblies and instrumentation for ground applications.')],
     ('Manufacturing specialities','/manufacturing/')),
    ('Air','Aviation and aerospace','coast.webp','Illustration of a helicopter flying along a coastline',
     'Power on the ground.','Aviation programmes draw on our work in ground power, electrical equipment and precision manufacturing.',
     [('Ground power','AuxiPower Dynamics makes rectifier units and battery chargers for aviation ground support.'),('Electronic assemblies','The group develops embedded controls and power electronics.'),('Aerospace supply','Associated manufacturers supply machined parts and spares for aviation programmes.')],
     ('Power electronics','/manufacturing/#power-electronics')),
    ('Sea','Naval and maritime','sector-sea.jpg','Illustrative photograph of a vessel moored alongside a quay',
     'Maritime electronics and energy.','For naval and maritime programmes, our research teams study energy storage while engineers work on electronics and power supplies.',
     [('Energy research','Our scientists study materials for batteries and supercapacitors, with naval energy storage among the intended applications.'),('Marine electronics','Engineering work covers radio-frequency electronics, instrumentation and specialised power supplies.'),('Intelligent systems','Our development interests include embedded computing and automation for maritime platforms.')],
     ('Energy research','/research/#domain-3'))
]
for name, tag, file, alt, heading, copy, rows, action in DOMAINS:
    slug = name.lower()
    body = banner(file,alt,tag,name,slug)
    body += split('Areas of work',heading,f'<p class="lead">{copy}</p>'+entries(rows)+link(*action))
    body += related(*(d for d in DOMAIN if d[0]!=name),tag='Other domains')
    page('/'+slug+'/',name,copy,body,photo=file)

# Manufacturing and network share one set of names and links.
COMPANIES = {
    'indsro': ('INDSRO Defence','Baddi'),
    'auto': ('Auto Leaf India','Baddi, Sonipat'),
    'saroj': ('Saroj Industries','Baddi'),
    'ils': ('ILS Additive Technologies',''),
    'rubber': ('INDSRO Rubber Industries','Pune'),
    'auxi': ('AuxiPower Dynamics','Pune region'),
    'sharma': ('Sharma Enterprises','Pune'),
    'evincere': ('Evincere Software Solutions','Pune region')
}
SPECIALITIES = [
    ('machining-and-assembly','Machining and assembly','Precision machining and mechanical assembly for tracked and wheeled vehicles.',['auto','sharma']),
    ('forgings-and-castings','Forgings and castings','Machined forgings and castings for vehicle programmes.',['indsro']),
    ('formed-sheet-metal','Formed sheet metal','Forming and machining of panels, housings and mudguards.',['saroj','sharma']),
    ('rubber-and-composites','Rubber and composites','Moulded rubber parts and metal–rubber composites, including seals and hoses.',['rubber']),
    ('power-electronics','Power electronics','Ground power equipment, rectifier units and battery chargers for aviation.',['auxi']),
    ('electro-pneumatics','Electro-pneumatics','Pressure regulators and related assemblies from the Sonipat operation.',['auto']),
    ('additive-manufacturing','Additive manufacturing','Large-format printing and robotic print cells for industrial parts.',['ils']),
    ('electronics','Electronics','Electronic assemblies including audio-visual warning devices.',['evincere'])
]
def company_links(keys):
    return '<div class="actions">'+''.join(link(COMPANIES[k][0],'/industrial-network/#'+k) for k in keys)+'</div>'

body = banner('machining.webp','Illustration of a milling machine working on a metal billet','Industrial production','Manufacturing','wide')
body += split('Production','Eight specialities.',disclosures([(k,n,t,company_links(ids)) for k,n,t,ids in SPECIALITIES]),anchor='specialities')
body += split('Industrial network','Where we make it.', '<p class="lead">The group works across Baddi in Himachal Pradesh, Sonipat in Haryana and the Pune region in Maharashtra.</p>'+link('Explore the eight companies','/industrial-network/'),'dark')
body += related(('Engineering','/defence-technologies/'),('Land, Air and Sea','/land-air-sea/'))
page('/manufacturing/','Manufacturing','Eight manufacturing specialities across INDSRO’s industrial network in India.',body,'Manufacturing','machining.webp')

def listing(heading,filters,rows,anchor,item):
    buttons = ''.join(f'<button type="button" data-filter="{key}" aria-pressed="{"true" if key=="all" else "false"}">{name}</button>' for key,name in filters)
    targets = ''.join(f'<span id="{key}" class="target" aria-hidden="true"></span>' for key,_ in filters if key != 'all')
    return f'''<section class="block paper listing" id="{anchor}" data-unit="{item}">{targets}
        <div class="list-head"><h2>{heading}</h2>
        <div class="filters" role="group" aria-label="Filter {item}" hidden>{buttons}</div></div>
        <div role="status" class="sr"></div>
        <div class="records">{rows}</div></section>'''

records = ''
for key,(name,place) in COMPANIES.items():
    tags = ' '.join(x for x in ('baddi','sonipat','pune') if x in place.lower())
    service_links = ''.join(link(title,'/manufacturing/#'+slug,'plain') for slug,title,_,ids in SPECIALITIES if key in ids)
    records += f'<article id="{key}" class="directory" data-tags="{tags}"><h3>{name}</h3><p>{place or "Location unlisted"}</p><div>{service_links}</div></article>'
body = intro('Manufacturing','Industrial network','Eight associated companies bring together mechanical, electrical and electronic manufacturing. Select a speciality to see what each company makes.')
body += listing('Companies',[('all','All locations'),('baddi','Baddi'),('sonipat','Sonipat'),('pune','Pune region')],records,'companies','companies')
body += related(('Manufacturing','/manufacturing/'),('About INDSRO','/about-us/'))
page('/industrial-network/','Industrial network','Explore INDSRO’s eight associated companies by location and manufacturing speciality.',body,'Manufacturing')

body = banner('electronics.webp','Illustration of an electronic chip on a circuit board','Defence and aerospace','Engineering','wide')
body += split('Engineering disciplines','Electronics, mechanics and materials.',disclosures([
    ('rf','Radio-frequency electronics','Our electronics work includes microwave components, radio-frequency circuits and printed circuit assemblies.',''),
    ('controls','Power and embedded systems','Teams develop power supplies, conversion equipment and embedded controls for industrial and aerospace applications.',link('Power electronics','/manufacturing/#power-electronics')),
    ('intelligent','Intelligent systems','The intelligent systems group works on instrumentation, embedded computing and robotics.',link('Applied research','/research/#domain-2')),
    ('mechanical','Mechanical engineering','Engineers design and model precision components and assemblies for production in India.',link('Manufacturing','/manufacturing/')),
    ('materials','Materials engineering','Research into functional composites and surface properties informs how teams choose and test materials.',link('Advanced materials','/research/#domain-1'))
]),anchor='capabilities')
body += split('Engineering services','Design and validation.', '<p class="lead">Engineering teams work on individual design or testing assignments as well as complete development programmes.</p><p>Projects can cover modelling, prototyping, testing and the move into production. The engineering team works with the manufacturer responsible for the finished part.</p>', 'dark','services')
body += split('Indigenisation','Production in India.', '<p class="lead">INDSRO develops local sources for mechanical parts and electronic assemblies.</p><p>For a new design, the group can draw on its own materials research, electronics team and production companies. The scope depends on the requirements of the programme.</p>'+link('Industrial network','/industrial-network/'),anchor='indigenisation')
body += related(('Research','/research/'),('Manufacturing','/manufacturing/'))
page('/defence-technologies/','Engineering','Electronic, mechanical and materials engineering for Indian defence and aerospace programmes.',body,'Engineering','electronics.webp')

# Research, academic programmes and journal records.
body = intro('Research and innovation','Applied research','Our scientists work in four fields, from the structure of a material to the electronics inside an instrument.',('Browse publications','/publications/'))
body += split('Research programme','Four fields of study.',disclosures([
    ('domain-1','Advanced materials','The materials group studies nanostructures, functional composites and surface engineering. Published work includes carbon networks for energy storage.',link('Materials publications','/publications/#materials')),
    ('domain-2','Intelligent systems','The iDAT team brings together electronics, firmware and software for instrumentation and robotics.',link('Engineering disciplines','/defence-technologies/#capabilities')),
    ('domain-3','Energy and sustainability','Research on batteries and supercapacitors includes studies of sodium vanadate nanobelts and graphene-based materials.',link('Energy publications','/publications/#energy')),
    ('domain-4','Bioengineering','Researchers study biosensors, diagnostics and biomedical instruments with academic collaborators.',link('Bioengineering publications','/publications/#bioengineering'))
]),anchor='fields')
body += split('Research facilities','Innovation Centre','<p class="lead">INDSRO is establishing a shared centre for the four research groups.</p><p>The plans include six laboratories, with space for materials research, electronics, instrumentation and prototype testing.</p>'+link('Planned facilities','/innovation-centre/'),'dark')
body += related(('Publications','/publications/'),('Students and internships','/students/'),('Leadership','/leadership/'))
page('/research/','Applied research','INDSRO research in advanced materials, intelligent systems, energy and bioengineering.',body,'Research')

body = intro('Research and innovation','Innovation Centre','INDSRO is establishing a centre where scientists and engineers can develop prototypes together. The laboratories are still in planning.')
body += split('Planned facilities','Six laboratories.',entries([
    ('Advanced materials','Nanomaterials and functional composites.'),('Embedded electronics','Hardware and embedded systems.'),('Sensors','Sensor design and characterisation.'),('Energy','Energy materials and electrochemistry.'),('Biomedical engineering','Biosensors and medical instrumentation.'),('Prototyping','Prototype development, testing and validation.')]))
body += related(('Vision 2029','/vision-2029/'),('Research','/research/'),('Students','/students/'))
page('/innovation-centre/','Innovation Centre','Planned facilities for interdisciplinary research and prototyping at INDSRO.',body,'Research')

body = intro('Research and innovation','Students and internships','INDSRO works with partner institutes on industrial training, internships and engineering projects.')
body += split('Education','Work with partner institutes.',entries([
    ('Industrial training','Students learn alongside engineers through internships and practical assignments.'),
    ('Industry projects','Students and faculty work on questions from the group’s research and manufacturing teams.'),
    ('Entrepreneurship clubs','Campus clubs give students space to explore their own ideas and develop early concepts.'),
    ('Academic research','Shared work can include sponsored research, joint publications and intellectual property.')]))
body += related(('Research','/research/'),('Publications','/publications/'))
page('/students/','Students and internships','Industrial training, student projects and academic research with INDSRO’s partner institutes.',body,'Research')

PAPERS = [
    ('bioengineering','Bioengineering','2026','Discover Nano','Synergistic phyto-formulated microemulsion for improved collagen deposition and healing of infected wounds','10.1186/s11671-026-04845-7'),
    ('bioengineering','Bioengineering','2026','IET Nanobiotechnology','Enhanced cytotoxicity of aqueous Aloe–silver nanoparticles against human glioma U-87 MG cell line','10.1049/nbt2/1937831'),
    ('energy','Energy storage','2025','Journal of Materials Chemistry A','Layered sodium vanadate (NaV₈O₂₀) nanobelts: a new high-performing pseudocapacitive material for sodium-ion storage applications','10.1039/d4ta08624d'),
    ('energy','Energy storage','2025','Batteries & Supercaps','Electrochemical iodination of graphene oxide via redox additive electrolyte: a new approach for high-capacitance supercapacitors','10.1002/batt.202500410'),
    ('materials','Advanced materials','2024','Nanoscale Horizons','Surface modification of a biomass-derived self-supported carbon nano network for field emitter devices and supercapacitors','10.1039/d4nh00314d'),
    ('energy','Energy storage','2023','ACS Applied Energy Materials','One-dimensional layered sodium vanadate nanobelts: a potential aspirant for high-performance supercapacitor applications','10.1021/acsaem.3c00030')
]
records = ''
for field,topic,year,journal,title,doi in PAPERS:
    records += f'''<a class="publication" data-tags="{field}" href="https://doi.org/{doi}">
    <div><p>{year} · {topic}</p><p>{escape(journal)}</p></div>
    <h3>{escape(title)}</h3><span>Read paper</span></a>'''
body = intro('Research and innovation','Publications','Selected papers by INDSRO scientists and their co-authors. Each title links to the original journal.')
body += listing('Papers',[('all','All areas'),('bioengineering','Bioengineering'),('energy','Energy storage'),('materials','Advanced materials')],records,'library','papers')
body += related(('Research','/research/'),('Leadership','/leadership/'))
page('/publications/','Publications','Browse selected scientific papers by INDSRO researchers and co-authors.',body,'Research')

body = intro('Company','About INDSRO','INDSRO Defence and Aerospace Technologies Pvt. Ltd. is an Indian consortium of researchers, engineers and manufacturers.',('Industrial network','/industrial-network/'))
body += split('Purpose','Develop and make in India.','''<p class="lead">Our purpose is to turn research in India into products that Indian companies can manufacture.</p>
<p>Our eight associated companies bring more than 35 years of collective experience serving the Indian Armed Forces, defence organisations and research institutions.</p>
<p>We work across land, air and sea, with manufacturing in Baddi, Sonipat and the Pune region.</p>''' + link('Land, Air and Sea','/land-air-sea/'))
body += split('How we work','From an idea to a product.',entries([
    ('Applied research','Scientists investigate questions in materials, electronics, energy and bioengineering.'),
    ('Product development','Engineers use the research to design, prototype and test products.'),
    ('Production','Specialist companies make the parts and assemblies. The group also develops partnerships for licensing and commercial production.')]),'dark')
body += related(('Leadership','/leadership/'),('Vision 2029','/vision-2029/'),('Newsroom','/newsroom/'))
page('/about-us/','About INDSRO','An Indian consortium linking applied research, engineering and precision manufacturing.',body,'Company')

body = intro('Company','Leadership and team','Our scientists and engineers bring experience from industry, academia and government-funded research.')
body += split('Leadership','Research leads.',entries([
    ('Dr. Atul Kulkarni','Chief Technology Officer<br>His research spans biosensors, nanomaterials and the translation of scientific work into products.'),
    ('Dr. Vinay S. Kulkarni','Head of Intelligent Systems<br>His work includes embedded electronics, microelectromechanical systems and radio-frequency filters.')]))
body += split('Engineering and operations','Project team.',entries([
    ('Abhijeet Belikar','Project Lead'),('Chinmay Khedekar','Senior R&D Engineer, Intelligent Systems'),
    ('Vitthal Khandagale','Manager, Defence Documentation and Tenders'),('Abhijeet Deshpande','Manager, Sales'),
    ('Akshay Jagdale','Senior Project Engineer'),('Chaitanya Shimangaokar','Junior Engineer')]),'dark')
body += related(('About INDSRO','/about-us/'),('Publications','/publications/'))
page('/leadership/','Leadership and team','INDSRO’s research leadership and project team.',body,'Company')

body = intro('Company','Vision 2029','Our plans for research facilities, product development and manufacturing in India. The milestones below describe our goals for each year.')
body += split('Strategic plan','Priorities by year.',entries([
    ('2026 · Research centre','Establish the Innovation Centre, bring the team together and set research priorities with academic and industry partners.'),
    ('2027 · Technology','Expand materials and embedded systems laboratories and develop local testing and electronics capabilities.'),
    ('2028 · Products','Develop products, validate prototypes, pursue certification and expand research partnerships.'),
    ('2029 · Manufacturing','Increase production, strengthen corporate governance and pursue a public listing, subject to regulatory approval.')]))
body += related(('Innovation Centre','/innovation-centre/'),('About INDSRO','/about-us/'))
page('/vision-2029/','Vision 2029','INDSRO’s research, product development and manufacturing goals through 2029.',body,'Company')

body = intro('Company','Newsroom','Research and engineering highlights from across INDSRO.')
body += split('Engineering','Inside an electronic assembly.', '''<figure><img class="micro" src="/assets/microscope.jpg" loading="lazy" width="560" height="560" alt="An engineer examining a circuit board under a digital microscope">
<figcaption>Digital microscopy of a circuit board.</figcaption></figure>
<p>Under a digital microscope, engineers can examine the surface of an electronic assembly. X-ray imaging gives them a second view of its interior.</p>''' +link('Engineering disciplines','/defence-technologies/'))
body += split('Research','Energy storage at the nanoscale.','<p class="lead">How do materials store charge?</p><p>Our researchers and their co-authors have published studies on sodium vanadate nanobelts and graphene-based materials for batteries and supercapacitors.</p>'+link('Energy storage papers','/publications/#energy'),'dark')
body += split('Manufacturing','Across the group.', '<p class="lead">Auto Leaf India works in two locations. The Baddi team focuses on machining and assembly, while the Sonipat team specialises in electro-pneumatics.</p>'+link('Explore the industrial network','/industrial-network/'))
page('/newsroom/','Newsroom','Research and engineering highlights from INDSRO and its associated companies.',body,'Company')

def info(route,title,items):
    body=intro('Site information',title,'INDSRO Defence and Aerospace Technologies Pvt. Ltd.')
    topics={'/privacy/':'Data and cookies','/terms/':'Using this site','/credits/':'Sources and context'}
    body+=split('Website',topics[route],entries(items))
    page(route,title,'INDSRO website information and '+title.lower()+'.',body)
info('/privacy/','Privacy',[
    ('Browsing','These pages present company information. The site code does not collect visitor details or use advertising pixels or analytics scripts.'),
    ('Cookies and storage','The site code sets no cookies and uses no browser storage. The hosting provider may use cookies for access control and keep technical logs when serving pages.'),
    ('Journal links','Opening a paper takes you to a separate publisher website through its DOI. The publisher’s privacy practices apply there.')])
info('/terms/','Terms of use',[
    ('Company information','Descriptions of programmes and capabilities are for general information. Project scope and commercial commitments depend on separate agreements.'),
    ('Plans and illustrations','Future milestones are goals and may change. The images illustrate fields of work. See the image credits for details.'),
    ('Third-party material','Journal articles belong to their authors or publishers. External links lead to independent websites.')])
info('/credits/','Image credits',[
    ('Home, Land and Air','The research rover and coastal helicopter are illustrations from the INDSRO website. They depict possible operating environments.'),
    ('Sea','The illustrative harbour photograph comes from INDSRO’s maritime section. It does not identify a customer or programme.'),
    ('Engineering and Manufacturing','The circuit board and milling machine are illustrations from INDSRO’s engineering and manufacturing collection.'),
    ('Newsroom','The digital microscopy photograph comes from INDSRO’s research material.')])

# Preserve existing inbound paths for content that has moved into a shorter section.
ALIASES = {'/engineering-services/':'/defence-technologies/#services',
           '/indigenisation/':'/defence-technologies/#indigenisation',
           '/cookies/':'/privacy/'}
for old,destination in ALIASES.items():
    directory = OUT / old.strip('/')
    directory.mkdir(exist_ok=True,parents=True)
    (directory/'index.html').write_text(f'''<!doctype html><html lang="en-IN"><head>
    <meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
    <title>INDSRO</title><meta name="robots" content="noindex,nofollow">
    <meta http-equiv="refresh" content="0;url={destination}"><link rel="stylesheet" href="/assets/site.css">
    </head><body><main class="block">{link('Continue to INDSRO',destination)}</main></body></html>''',encoding='utf-8')
(OUT/'robots.txt').write_text('User-agent: *\nDisallow: /\n')
(root/'route-map.json').write_text(json.dumps({'pages':ROUTES,'redirects':ALIASES},indent=2,ensure_ascii=False)+'\n', encoding='utf-8')
print(f'Built {len(ROUTES)} pages and {len(ALIASES)} redirects.')
