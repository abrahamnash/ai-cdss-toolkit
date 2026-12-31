"""Rough keyword sorting of a title, conditions or abstract into the Atlas's 37 specialties."""
import re
K={
"Ophthalmology":r"retin|ophthal|eye\b|eyes\b|ocular|glaucoma|cataract|macula|fundus|kerato|cornea|myop|refractive|vision loss|strabism|optical coherence",
"Dermatology":r"dermat|skin (?:lesion|cancer|disease)|melanoma|psoria|eczema|acne|vitiligo|basal cell|alopecia",
"Ear, nose and throat":r"otolaryng|nasopharyngolaryng|\bear\b|otitis|hearing|laryngea|laryngec|sinusitis|vocal|tonsil|cochlear|head and neck|voice disorder|glottis|vestibular schwannoma",
"Dental and oral health":r"dental|dentist|teeth|tooth|orthodon|periodon|caries|endodon|oral health|gingiv|gummy|maxill|mandib|implantolog",
"Psychiatry and addiction":r"psychiat|depress|anxiety|schizo|bipolar|suicid|autis|adhd|mental (?:health|disorder|illness)|substance use|opioid use|alcohol use|addict|ptsd|psychosis|smoking cessation|obsessive|insomnia",
"Neurology and stroke":r"stroke|epilep|seizure|parkinson|alzheimer|dementia|multiple sclerosis|migraine|neurolog|cognitive impairment|cerebr(?:al|o)|neurodegen|\beeg\b|headache|\bals\b|neuropath|(?:cerebral|intracranial|brain) aneurysm|brain mri",
"Neurosurgery and spine":r"neurosurg|spin(?:e|al)\b|back pain|scoliosis|glio(?:ma|blastoma)|brain tumou?r|traumatic brain|hydroceph|lumbar|disc herniation|brain metasta|mening",
"Cardiology":r"pulmonary (?:vein|hypert|arter)|bundle branch|pacing|cardi(?:ac|o|olog)|heart|atrial fib|arrhythm|\becg|electrocardio|coronary|echocardio|hypertens|myocard|\bpci\b|valv(?:e|ular)|aortic stenosis|atheroscl|cholesterol|lipid",
"Heart, chest and vascular surgery":r"cardiac surg|aort(?:a|ic) (?:dissect|aneurysm|surgery)|aneurysm abdominal|abdominal aortic|thoracic surg|vascular surg|coronary artery bypass|\bcabg|peripheral arter|varicose|lung resection|carotid sten",
"Pulmonology and sleep":r"pulmon(?!ary (?:vein|hypert|embol|arter))|lung (?:disease|function|nodule)|pleura|pneumothora|asthma|\bcopd|pneumon|respirator|sleep apn|\bosa\b|sleep (?:stag|stud)|bronch|spirom|polysomn|interstitial lung",
"Gastroenterology and liver":r"colonosc|polyp|colorect|colon\b|enteroscop|gastric|stomach|adenoma detect|endosc|gastro|liver|hepat|bowel|crohn|colitis|cirrho|helicobacter|esophag|oesophag|pancreat|capsule|biliary|\bbile",
"Nephrology":r"kidney|renal|dialysis|nephro|glomerul|hemodialysis",
"Endocrinology and diabetes":r"diabet|glucose|insulin|thyroid|osteopor|endocrin|metabolic syndrome|glycem|\bhba1c|bone density|pituitar|adrenal",
"Hematology and transfusion":r"h(?:a)?ematolog|an(?:a)?emia|leuk(?:a)?emia|lymphoma|myeloma|transfus|sickle|thrombo(?:sis|embol)|coagul|hemophil|bone marrow|t-cell|myelodys",
"Rheumatology":r"rheumat|lupus|arthritis|spondyl|gout\b|sclerosis, systemic|systemic sclerosis|sjogren|vasculitis",
"Allergy and immunology":r"allerg|anaphyl|immunodef|urticaria|penicillin",
"Infectious disease":r"infect|sepsis|septic|covid|sars-cov|tubercul|\bhiv|malaria|antibiotic|antimicrob|influenza|virus|bacteri|fever\b",
"Oncology":r"cancer|carcinoma|tumou?r|\bnsclc\b|oncolog|neoplas|chemother|radiother|metasta|radiation therapy|malignan|survivorship",
"Obstetrics and gynecology":r"pregnan|antenatal|prenatal|maternal|obstet|gyn(?:a)?ecol|fetal|foetal|preterm|cervical|ovarian|endometr|labou?r\b|postpartum|\bivf|embryo|infertil|preeclamp|uterin|vulv|breastfeed|menopaus|cesarean|caesarean",
"Urology":r"urolog|prostat|bladder|urinary|ureter|kidney stone|uroflow|incontinence",
"Orthopedics and sports medicine":r"orthop|fractur|knee|\bhip\b|arthroplast|osteoarth|shoulder|musculoskel|ligament|sport|osteonecro|rotator|bone age|wrist",
"Plastic surgery and burns":r"burn(?:s|ed)?\b|plastic surg|wound|reconstructive|cleft|pressure (?:ulcer|injur)|diabetic foot|aesthetic",
"General surgery and trauma":r"surg(?:ery|ical)|trauma|appendic|hernia|cholecyst|laparosc|postoperative|bariatric",
"Anesthesia and pain":r"an(?:a)?esth|\bpain\b|nerve block|intraoperat|sedation|airway|intubat|laryngoscop|hypotension|perioperat|analges",
"Critical care":r"intensive care|\bicu\b|critical(?:ly)? (?:ill|care)|mechanical ventil|\bards\b|shock\b|cardiac arrest|delirium|\bmimic\b|deteriorat|eicu",
"Emergency medicine":r"emergency|triage|resuscit|ambulance|prehospital|chest pain|acute abdom",
"Pediatrics and newborn care":r"p(?:a)?ediatr|child|neonat|newborn|infant|adolesc|congenital",
"Geriatrics and palliative care":r"geriatr|older (?:adult|people|patient)|elderly|frail|palliat|end.of.life|advance care|falls?\b|nursing home|\bag(?:e)?ing\b",
"Primary care and prevention":r"primary care|general practi|family medicine|prevent(?:ive|ion)|vaccinat|screening program|health check|lifestyle",
"Public health, travel and occupational medicine":r"public health|occupation|epidemi|outbreak|surveillance|travel|workplace",
"Toxicology and poisoning":r"poison|overdos|toxicol|envenom|snakebite",
"Radiology":r"radiolog|\bmri\b|\bct\b|x-ray|radiograph|mammogra|ultraso|imaging|magnetic resonance|tomograph|\bpet\b|scan\b|segmentation",
"Pathology and laboratory":r"patholog|histolog|whole.slide|cytolog|laboratory|blood smear|biopsy|microscop",
"Genetics and rare disease":r"rare (?:disease|bone|syndrome)|genetic|genom|gaucher|fabry|hereditary|inherited|syndrome.*gene|variant|phenotype ontology|undiagnosed|lysosom|mendelian",
"Medication safety and care transitions":r"medication|prescri|drug interact|adverse drug|pharmac(?:y|ist|ovig)|discharge|readmission|polypharm|deprescrib",
"Nutrition and obesity medicine":r"nutrit|obes|diet(?:ary)?\b|weight loss|malnutr|feeding|\bbmi\b",
"Rehabilitation medicine":r"rehabilit|physiother|gait\b|exoskel|cerebral palsy|prosthe|motor recover|balance train|physical therap|spasticity"}
R={k:re.compile(v,re.I) for k,v in K.items()}
WEAK={"Radiology","Pathology and laboratory","General surgery and trauma","Primary care and prevention","Public health, travel and occupational medicine","Oncology","Pediatrics and newborn care","Infectious disease"}
def classify(title,extra="",n=2,w=1):
    s={}
    for k,r in R.items():
        a=len(set(m.lower() for m in r.findall(title))); b=len(set(m.lower() for m in r.findall(extra)))
        v=3*min(a,2)+w*min(b,3)
        if v: s[k]=v-(1.5 if k in WEAK else 0)
    if not s: return []
    top=sorted(s.items(),key=lambda x:-x[1]); return [k for k,v in top[:n] if v>=max(.4,top[0][1]*.6)]
