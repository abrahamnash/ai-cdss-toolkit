"""Population and Gaucher gene facts by region. Every quote is matched by machine to the saved PubMed record."""
import csv, json, glob, os, re, sys
src, out = sys.argv[1:3]
A = {}
for f in glob.glob(src + '/*.txt'):
    try: d = json.load(open(f, encoding='utf-8'))
    except Exception: continue
    for a in (d.get('articles') or []) if isinstance(d, dict) else []: A[a['identifiers']['pmid']] = a
R = [
('World','All countries','About 1.5 in 100,000 babies are born with Gaucher disease','', 'The global birth prevalence of GD was 1.5 cases','35867706',''),
('North America','South Florida, US','Almost two-thirds of the type 1 patients carried two copies of N370S, reflecting a large Ashkenazi Jewish population','N370S','Almost two-thirds were homozygous for the N370S mutation, reflecting the large Ashkenazi Jewish population in South Florida.','24685312','One region with an unusual population. Not the whole country'),
('North America','African American patients, US','The usual changes were not seen. L444P and gene rearrangements were common, and patients differed a lot from each other','L444P, gene rearrangements','The common mutations N370S, c.84-85insG, IVS2+1 G-->A, and R463C were not seen.','11241475','Small group. A short test panel would miss many of these patients'),
('Latin America and Caribbean','Brazil','N370S made up 41% of the changed gene copies; N370S with RecNciI was the most frequent pair','N370S, RecNciI, L444P','The most frequent allele found was N370S (p.(Asn409Ser)) (41.0%)','38053927','72 patients'),
('Latin America and Caribbean','Argentina','N370S 46.8% and RecNciI 21% of changed gene copies','N370S, RecNciI','N370S and RecNciI were the most prevalent mutations found (46.8% and 21% respectively)','9856561','31 patients, 1998'),
('Latin America and Caribbean','Colombia','Three changes found first in Colombia were frequent there','c.595_596delCT, c.898delG, p.D419H','with high prevalence among Colombian patients','16185907','2005. The usual short panels do not include these'),
('Latin America and Caribbean','Mexico and Spain','L444P and N370S were the most frequent','L444P, N370S','The most frequent variants were c.1448T>C/p.Leu483Pro/L444P and c.1226A>G/p.Asn409Ser/N370S.','34134921','Mixed group: 69 Mexican and 369 Spanish patients'),
('Western Europe','Europe and US compared','About 90% of patients in Europe and the US have type 1, which spares the brain. The share is lower elsewhere','','Type-1 Gaucher disease, which affects the majority of patients (90% in Europe and USA, but less in other regions)','28218669','Review article'),
('Western Europe','Spain and Portugal','About 1 in 149,000 people; 88% type 1, 7% type 2, 5% type 3','','The prevalence of GD was 1/149,000 inhabitants; 88.3% were type 1, 6.7% type 2, and 5.0% type 3.','22429443',''),
('Western Europe','Northern Sweden and southern Italy','A type that affects the brain, first described in northern Sweden, comes from L444P. Two copies of L444P is also the most frequent pair in southern Italy','L444P','the genotype [L444P]+[L444P] is the most frequently encountered in Southern Italy','28003644',''),
('Eastern Europe and Central Asia','Slovakia','Five changes made up 75% of changed gene copies','N370S, L444P, G377S, D409H, RecNciI','Five mutations (N370S, L444P, G377S, D409H and RecNciI) accounted for 75% of the mutant alleles.','25946768',''),
('Eastern Europe and Central Asia','North Macedonia','N370S was found in every patient; a double change, D409H with H255Q, was also frequent','N370S, D409H;H255Q, 1263del55','All genotypes contained the N370S variant, which was detected with an overall prevalence of 60.7%.','35845720','14 patients'),
('Eastern Europe and Central Asia','Albania and the Balkans','A double change, H255Q with D409H, is frequent in the Balkans','D409H;H255Q','homozygous for the rare GBA1 complex allele p.[His294Gln;Asp448His] that is frequently found in Balkan populations','41536045','Case report'),
('Middle East and North Africa','Ashkenazi Jews, any country','About 1 birth in 800, against 1 in 40,000 to 60,000 in the general population','N370S','rising to 1/800 in Ashkenazi Jews','28218669','Review article'),
('Middle East and North Africa','Egypt','Type 3, which affects the brain, was the most common type (54.5%). Two copies of L444P in 58% of those tested','L444P','homozygous L444P was the most common (n=35/60, 58.3%)','34310471','One center, 20 years'),
('Middle East and North Africa','Syria','Two copies of L444P in 63% of children tested','L444P','were homozygous for the L444P mutation','26336018','19 children'),
('Middle East and North Africa','Iran','L444P 32.7% and N370S 19.2% of changed gene copies','L444P, N370S','The most common GBA mutation in the population was p.L483P with an allele frequency of 32.7%, followed by p.N409S (19.2%).','34282371','The paper uses the newer names: L483P is L444P, and N409S is N370S'),
('Middle East and North Africa','Iraq and Turkey','N370S is common here: Iraq 58%, Turkey 30%','N370S','N370S clustered in West Asia (Iraq 58%, Turkey 30%)','42083048','Review of 58 studies'),
('Middle East and North Africa','Tunisia','Type 1 is by far the most common (20 of 27 patients)','','Type 1 is by far the most common one.','14744639','2004, 27 patients'),
('Sub-Saharan Africa','South Africa, Black patients','N370S was absent. Most of the changes in this group could not be identified','L444P in some; most unknown','was absent from the Negroid patients','8937765','8 patients, 1996. The quote keeps the paper’s outdated racial term'),
('Sub-Saharan Africa','South Africa, Ashkenazi Jewish people','About 1 in 20 carries one changed copy','N370S','we estimate the disease carrier frequency in the Ashkenazim of South Africa to be 0.05, or approximately 1:20','8937765','1996'),
('Sub-Saharan Africa','West Africa and African ancestry','A change in the Gaucher gene that is linked to Parkinson disease is carried by about half of West African people with Parkinson. It is almost absent in Europeans and Asians','rs3115534-G','is carried by ~50% of West African PD cases','39668204','About Parkinson disease, not Gaucher disease. It shows why African patients need their own data'),
('Sub-Saharan Africa','Kenya','A national referral hospital saw about one patient a year','','giving a prevalence of 0.9 cases seen a year','19537419','9 patients, 2008. Probably undercounted: this shows who was diagnosed'),
('South Asia','India','L444P was the most common change (62% of patients)','L444P','The mutation p.Leu483Pro was identified as the most commonly occurring Gaucher disease mutation in the study (62% patients).','30764785','100 patients. The paper uses the newer name'),
('East and Southeast Asia','All Asia','L444P is the most common change (46%). N370S is rare or absent in East Asia','L444P','The GBA1 variant L444P was the most prevalent (pooled proportion: 0.46)','42083048','Review of 58 studies in 15 countries. It advises broad gene reading over short panels'),
('East and Southeast Asia','Thailand','85% had a type that affects the brain (type 3 44.5%, type 2 40.7%). L444P made up 66% of changed gene copies','L444P','GD3 (44.5%) was the most common phenotype, followed by GD2 (40.7%) and GD1 (14.8%)','34930372',''),
('East and Southeast Asia','South Korea','N370S was not found. L444P 26%, G46E 16%, F213I 13%','L444P, G46E, F213I','the GBA mutation p.L483P was the most common (30/116 alleles, 26%), followed by p.G85E (16%), p.F252I (13%), and p.R296Q (9%)','33176831','58 families. The paper uses the newer names'),
('East and Southeast Asia','Taiwan','L444P 53.5% and RecNciI 25% of changed gene copies in types 1 and 3','L444P, RecNciI','account for 53.5% Gaucher chromosome','16546416','2006'),
('East and Southeast Asia','Japan','L444P with L444P or F213I made up 83% of those first thought to have type 1 who later developed brain signs','L444P, F213I','L444P/L444P and L444P/F213I genotypes accounted for 83% in group B','19481486','42 patients with type 3'),
('Oceania','Australia','About 1 in 57,000 births','','The prevalence ranged from 1 per 57000 live births for Gaucher disease','9918480','1980 to 1996'),
('Oceania','Pacific islands and New Zealand','Not known. We found no published gene study','','','','Gap'),
]
n = lambda s: re.sub(r'\W+', ' ', s).strip().lower()
bad = 0
with open(out, 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh); w.writerow(['region','population','fact','gene_changes_common_names','quote','paper','doi_or_pmid','year','read_level','caution','date_checked'])
    for reg, pop, fact, genes, q, pm, note in R:
        a = A.get(pm, {})
        if pm and n(q) not in n(a.get('abstract') or ''): bad += 1; print('QUOTE NOT FOUND', pm, q)
        w.writerow([reg, pop, fact, genes, q, a.get('title', ''), (a.get('doi') or ('PMID ' + pm if pm else '')), (a.get('publication_date') or {}).get('year', ''), 'summary only' if pm else '', note, '2026-12-31'])
print(len(R), 'rows, quotes not found:', bad)
