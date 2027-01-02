import json,re,collections,csv
R=json.load(open('repos.json'))
T=[ # technique, plain meaning, scaffolds, regex
('Treatment effects','What would happen to this person with each option','choose time dose',r'treatment.?effect|causal|counterfactual (treat|outcome|recurrent)|uplift|cate\b|ite\b|deconfound|dowhy|econml|off.?policy|potential outcome|confound|dose.?response|continuous.?valued'),
('Learning the best next step','Learns when to start, change or stop from past care','time dose',r'reinforcement|policy learning|contextual bandit|\bbandit|dynamic treatment|imitation learning|sepsis.*rl\b|inverse decision|q.?learning'),
('Time to an event','How long until it happens, not only whether','estimate time',r'surviv|time.?to.?event|hazard|competing risk|lifelines|length.?of.?stay|deephit|\bcox\b'),
('Honest uncertainty','Says how sure it is, and when it does not know','estimate read',r'conformal|calibrat|uncertaint|bayesian (neural|deep)|out.?of.?distribution|selective predict|abstain|learning to defer|defer'),
('Scorecards and rules','Models small enough to read and check by hand','estimate check',r'scorecard|score.?card|risk.?score|rule.?(list|set|extract|fit|learn)|\brules?\b|decision tree|sparse (tree|additive|decision|linear)|\bgam\b|additive model|interpretable (model|machine|ml|rule|class)|explainable boost|rashomon|imodels|autoscore|fasterrisk|gosdt|falling'),
('Concepts a doctor knows','Reasons through named ideas, such as an enlarged spleen','read estimate',r'concept|prototyp|protopnet|this looks like|logic explained|pytorch_explain|entropy'),
('Explaining any model','Shows which facts moved the answer','choose estimate read',r'shap\b|shapley|explain|explanation|attribution|saliency|interpretab|xai|counterfactual|recourse|feature importance|\blime\b|captum|dalex'),
('Choosing the next test','Picks the test most likely to change the plan','test',r'active (feature|learning|acquisition|sensing)|feature acquisition|value of information|next test|diagnos\w+ (agent|dialog|reasoning)|information.?gain|experiment.?design|adaptive sampl|audiogram'),
('Tables of patient facts','Learns from rows of ages, labs and drugs','estimate choose',r'tabular|autoprognosis|automl|gradient boost|auto.?ml|xgboost|small.?(data|size)'),
('Filling gaps and made-up data','Handles missing facts, or makes safe practice patients','estimate read',r'imput|missing (data|value)|synthetic|synthcity|synthea|generative.*(ehr|tabular|patient)|gain\b'),
('Vital signs and time series','Follows a patient hour by hour','watch time dose',r'time.?series|temporal|longitudinal|early warning|deteriorat|vital sign|icu\b|eicu|mimic|streaming|wearable|accelerom|ecg|electrocard|eeg\b|waveform|photopleth|signal'),
('Networks and graphs','Uses links between patients, drugs, genes or beds','choose allocate',r'graph|gnn|knowledge graph|network medicine|drug.?(drug|repurpos|interaction)|hypergraph|topolog|sheaf'),
('Scans and pictures','Finds, outlines or describes what an image shows','read',r'segment|x.?ray|radiolog|radiograph|cxr|\bct\b|\bmri\b|mammog|ultrasound|echocard|imaging|image|retina|fundus|oct\b|dermato|skin|endoscop|dicom|monai|nnunet|nn.?unet|vision|lesion|tumou?r'),
('Tissue under the microscope','Reads digital slides','read',r'patholog|histolog|whole.?slide|wsi\b|slide|microscop|cytolog|blood count|cbc\b'),
('Medical language','Reads notes, drafts text and answers in words','read agree check',r'clinical (note|text|nlp|language)|medical (llm|language|nlp|question|qa|dialog|report)|biomedical (nlp|language|entity)|\bllm|language model|\bgpt|clinicalbert|medcat|de.?identif|named entity|report generation|phenotyp|icd|coding\b|trial.?match|summari[sz]'),
('Proteins, genes and drugs','Finds or ranks targets and molecules','choose read',r'protein|molecul|genom|gene\b|rna\b|single.?cell|drug design|docking|variant|omics|expression|transcriptom|immun|antibiotic|antimicrobial'),
('Lists, beds and staff','Puts people, rooms and staff in the best order','allocate watch',r'schedul|queue|waiting list|bed\b|beds\b|capacity|simulation|simpy|discrete.?event|operating (room|theat)|theatre|patient flow|ambulance|emergency department|optimi[sz]ation.*(hospital|health)|tsp\b|travel?ling sales|roster|operational research|vehicle routing|demand'),
('Matching and fairness','Shares something scarce, and checks who loses out','allocate check',r'fairness|fairlearn|\bfair\b|bias|equit|dispar|allocation|matching|organ|transplant'),
('Learning without moving records','Hospitals train together and keep their data','estimate read',r'federat|differential.?priva|privacy|secure|swarm|split learning|homomorphic|dp-'),
('Staying right after launch','Watches for change and tells someone','watch',r'drift|monitor|dataset shift|distribution shift|mlops|model card|post.?deploy|cyclops|surveillance|outbreak|nowcast'),
('Testing it properly','Checks accuracy, benefit and reporting','estimate check',r'benchmark|evaluation|validation|decision curve|net benefit|prognostic|reporting guideline|cohort|phenotype library|patient.?level.?prediction|characteri[sz]ation|cohort.?method'),
('Plugging into the record','Connects to hospital software','check watch',r'fhir|hl7|cds.?hook|smart.?(on.?fhir|app|launch|web)|\bcql\b|omop|openmrs|medplum|hapi|\behr\b|\bemr\b|electronic health|snomed|loinc|terminolog|interoperab|clinical decision support|clinical.?reasoning'),
('Asking people what matters','Learns preferences and supports a shared choice','agree',r'preference|elicit|shared decision|utility|human.?ai|human.?in.?the.?loop|values?.?(alignment|based)|patient.?reported|conjoint|survey'),
]
H=re.compile(r'clinic|medic|health|patient|hospital|disease|cancer|tumou?r|ehr\b|emr\b|icu\b|mimic|diagnos|patholog|radiolog|drug|protein|genom|gene\b|cell|brain|heart|cardi|sepsis|covid|epidemi|nhs|fhir|omop|biomed|surg|nurs|therap|treatment|ecg|eeg|x-?ray|mri\b|\bct\b|care\b|survival|dicom|monai|snomed|molecul|rna\b|immun|ohdsi|cohort',re.I)
BAD=re.compile(r'TikZ|podcast|bike|contoso|azure|windows|dynamics|power ?bi|\\.net\\b|sharepoint|teams app|minecraft|satellite|summer.?school|presentation|poster\\b|homework|course|tutorial|workshop|website|\.github\.io|dotfiles|^\.github|thesis|template|slides?$|lecture|reading.?group|hackathon|docs?$|documentation|awesome|stock|tinder|music|mars\b|weather|udemy|competitive|internship|interview|syllabus|cookiecutter|homebrew|job|test.?repo|playground|textbook',re.I)
GEN={'Microsoft Research health','PyWhy','SHAP community','Fairlearn','Lee lab','AI4LIFE','Rudin interpretable ML','Ustun lab','Yu group','van der Schaar lab','Liò group and alumni','Survival analysis community','Conformal prediction tools','Auton Lab','MI2 explainable AI','Inria Soda','IBM trustworthy AI','CCAIM and Cambridge ML','OATML and CHI lab','Borgwardt lab','Feuerriegel lab','Vogt lab','Mila health','NHS simulation groups'}
BIG={'OpenSAFELY and Bennett Institute':6,'CDC modelling':15,'Broad Institute':25,'Alan Turing Institute':4,'Inria Soda':8,'Open hospital records':20,'NHS England data science':3,'NCBI and NLM AI':15,'OHDSI':6,'Mila health':10,'Microsoft Research health':20,'Decision support standards':8,'Vector Institute health AI':4,'MI2 explainable AI':4}
OUT=[]
for k,v in R.items():
    n=k.split('/')[1]; t=' '.join([n.replace('-',' ').replace('_',' '),v['d'],' '.join(v['topics'])]); tl=t.lower()
    if BAD.search(n) or BAD.search(v['d'][:60]) or not v['d'] and v['stars']<15: continue
    if v['lab'] not in GEN and not H.search(t): continue
    o=k.split('/')[0]
    if o=='microsoft' and not re.search(r'biomed|medic|radiolog|clinic|patient|health|pathol|InnerEye|protein|molecul|genom|causal|fairlearn|responsible-ai|rad-?dino|llava-med|biogpt',n+' '+v['d'],re.I): continue
    if o=='mila-iqia' and not H.search(t): continue
    if v['stars']<BIG.get(v['lab'],2): continue
    hits=[(len(re.findall(rx,tl)),-i) for i,(a,b,c,rx) in enumerate(T)]
    hits=[(h+(1 if re.search(T[-i][3],n.lower().replace('-',' ').replace('_',' ')) else 0),i) for h,i in hits if h]
    if not hits: continue
    m=T[-max(hits)[1]]; OUT.append(dict(repo=k,lab=v['lab'],stars=v['stars'],d=v['d'],lic=v['lic'] or '',up=v['up'],arch=v['arch'],lang=v['lang'],tech=m[0],scaf=m[2],health=bool(H.search(t))))
json.dump([OUT,[(a,b,c) for a,b,c,_ in T]],open('sorted.json','w')); print(len(OUT)); c=collections.Counter(o['tech'] for o in OUT); print(c.most_common()); print(collections.Counter(o['lab'] for o in OUT).most_common())
for a,*_ in T: print('\n##',a); [print('  ',o['stars'],o['repo'],'|',o['d'][:90]) for o in sorted([o for o in OUT if o['tech']==a],key=lambda o:-o['stars'])[:9]]
