import os
from pathlib import Path


SEED_DOCUMENTS = [
    {
        "filename": "menstrual_cycle_overview.txt",
        "content": """The Menstrual Cycle: A Comprehensive Overview

The menstrual cycle is a complex physiological process controlled by the hypothalamic-pituitary-ovarian (HPO) axis. A typical menstrual cycle lasts 28 days, though normal ranges span from 21 to 35 days. The cycle is divided into two main phases: the follicular phase (days 1-14) and the luteal phase (days 15-28).

During the follicular phase, follicle-stimulating hormone (FSH) stimulates the development of ovarian follicles. One dominant follicle emerges, producing increasing levels of estrogen. This estrogen rise triggers the thickening of the endometrial lining in preparation for potential implantation.

Ovulation occurs around day 14, triggered by a surge in luteinizing hormone (LH). The mature egg is released from the dominant follicle and enters the fallopian tube, where it may encounter sperm for fertilization.

The luteal phase follows ovulation. The empty follicle transforms into the corpus luteum, producing progesterone. Progesterone maintains the endometrial lining and inhibits further ovulation. If fertilization does not occur, the corpus luteum degenerates, progesterone levels drop, and menstruation begins.

Menstruation typically lasts 3-7 days, with average blood loss of 30-80 mL. The cycle then repeats. Variations in cycle length, flow volume, and symptoms are common and can be influenced by age, stress, body weight, medical conditions, and hormonal contraceptives.

Dysmenorrhea (painful periods) affects an estimated 50-90% of reproductive-age women. Primary dysmenorrhea is caused by excess prostaglandin production leading to uterine contractions. Secondary dysmenorrhea may result from conditions such as endometriosis, adenomyosis, or pelvic inflammatory disease.

Menstrual health is a critical indicator of overall reproductive health. Irregular cycles, absent periods (amenorrhea), or excessively heavy bleeding (menorrhagia) may signal underlying conditions requiring medical evaluation."""
    },
    {
        "filename": "pcos_research_review.txt",
        "content": """Polycystic Ovary Syndrome (PCOS): Current Research Landscape

Polycystic ovary syndrome (PCOS) affects 6-12% of women of reproductive age worldwide, making it one of the most common endocrine disorders. PCOS is diagnosed using the Rotterdam criteria, requiring at least two of: oligo-anovulation, clinical or biochemical hyperandrogenism, and polycystic ovaries on ultrasound.

The pathophysiology of PCOS involves complex interactions between genetic predisposition, insulin resistance, and hormonal imbalances. Approximately 50-70% of women with PCOS exhibit insulin resistance, which contributes to hyperandrogenism and metabolic complications.

Metabolic syndrome is significantly more prevalent in women with PCOS. Studies show increased risks of type 2 diabetes, cardiovascular disease, and non-alcoholic fatty liver disease. A 2023 meta-analysis found that women with PCOS have a 4-fold increased risk of developing type 2 diabetes compared to age-matched controls.

Treatment approaches vary based on symptoms and reproductive goals. Combined oral contraceptives remain first-line therapy for menstrual irregularity and hyperandrogenism. Metformin is recommended for insulin-resistant patients. For those seeking fertility, letrozole has emerged as the preferred ovulation induction agent over clomiphene citrate.

Lifestyle modification, including weight loss of 5-10% body weight, has been shown to improve menstrual regularity, ovulation rates, and metabolic parameters. A systematic review of 15 randomized controlled trials demonstrated that structured exercise programs significantly reduced androgen levels and improved insulin sensitivity in PCOS patients.

Emerging research focuses on the gut microbiome's role in PCOS pathogenesis. Studies have identified distinct microbial signatures in PCOS patients, with reduced bacterial diversity and altered metabolic pathways. Probiotic supplementation shows promise in improving hormonal profiles and metabolic markers.

Mental health comorbidities are significantly elevated in PCOS, with depression rates 2-3 times higher than the general population. Anxiety disorders affect approximately 30% of women with PCOS. Integrating psychological support into PCOS management is increasingly recognized as essential."""
    },
    {
        "filename": "endometriosis_global_perspective.txt",
        "content": """Endometriosis: A Global Health Perspective

Endometriosis affects approximately 190 million women worldwide, representing roughly 10% of reproductive-age women. Despite its prevalence, average diagnostic delay remains 7-10 years from symptom onset, highlighting significant gaps in awareness and clinical recognition.

The condition is characterized by the presence of endometrial-like tissue outside the uterus, most commonly on the pelvic peritoneum, ovaries, and rectovaginal septum. These ectopic lesions respond to hormonal stimulation, causing chronic inflammation, fibrosis, and adhesion formation.

Pain is the cardinal symptom, with 80% of patients reporting chronic pelvic pain. Dysmenorrhea, dyspareunia, dyschezia, and dysuria are common manifestations. Infertility affects 30-50% of women with endometriosis, making it a leading cause of reproductive morbidity.

Geographic and socioeconomic disparities in endometriosis care are substantial. Low- and middle-income countries (LMICs) face particularly acute challenges. A 2022 survey across 12 African nations found that endometriosis was absent from medical school curricula in 83% of institutions. Access to laparoscopic surgery, the gold standard for diagnosis, remains limited in resource-constrained settings.

Cost-of-illness studies estimate annual direct healthcare costs of $69 billion in the United States alone. Indirect costs including lost productivity, absenteeism, and presenteeism add substantially to the economic burden. Women with severe endometriosis report an average of 11 hours of lost work productivity per week.

Current treatment options include hormonal suppressive therapy (combined contraceptives, progestins, GnRH agonists) and surgical excision or ablation. Pain management strategies range from NSAIDs to multidisciplinary pain clinics. Fertility treatments may be necessary for those desiring pregnancy.

Research priorities include developing non-invasive diagnostic biomarkers, understanding the genetic basis of disease susceptibility, and evaluating the efficacy of novel anti-inflammatory agents. The World Endometriosis Research Foundation has established international data standardization initiatives to facilitate multi-center research collaboration.

Endometriosis research funding remains disproportionately low relative to disease burden. Advocacy organizations are pushing for increased government investment and recognition of endometriosis as a major public health concern."""
    },
    {
        "filename": "menstrual_equity_access.txt",
        "content": """Menstrual Equity and Access: Research and Policy Landscape

Menstrual equity refers to the equal and dignified access to menstrual products, education, and healthcare for all menstruating individuals. Period poverty—the lack of access to menstrual products, sanitation facilities, and menstrual health education—affects an estimated 500 million people globally.

Research demonstrates that inadequate menstrual hygiene management (MHM) has significant educational, economic, and health consequences. A systematic review of 42 studies found that 70% of girls in Sub-Saharan Africa reported missing school during menstruation. In India, 23% of girls drop out of school at menarche due to inadequate MHM provisions.

The economic impact of period poverty is substantial. A 2023 study estimated that menstruating individuals in the United States spend $5-$15 per cycle on menstrual products, totaling $300-$500 annually. For low-income individuals, this represents a significant financial burden contributing to the "tampon tax" inequity.

Policy responses have gained momentum. As of 2024, 23 U.S. states have eliminated sales tax on menstrual products. Scotland became the first country to mandate free menstrual products in all public buildings in 2020. India removed the 12% Goods and Services Tax on menstrual products in 2018.

Menstrual health research gaps are particularly pronounced in LMICs. A scoping review identified that 78% of menstrual health studies were conducted in high-income countries. Research on menstrual disorders in adolescent populations in Africa and South Asia remains limited.

The intersection of menstrual health and disability is an emerging research area. Women with physical disabilities, intellectual disabilities, and chronic conditions face unique MHM challenges. Studies indicate that 40-60% of women with disabilities report difficulty managing menstruation independently.

Environmental sustainability in menstrual product design is gaining attention. Reusable menstrual products (cups, cloth pads, period underwear) offer potential environmental benefits. Life cycle analyses suggest that menstrual cups produce 0.7% of the plastic waste of disposable products over a decade.

Workplace menstrual leave policies are being implemented in some countries. Japan (since 1947), Indonesia, South Korea, and several Indian states offer menstrual leave provisions. Research on the impact of such policies on productivity and gender equity remains limited but growing."""
    },
    {
        "filename": "puberty_menarche_research.txt",
        "content": """Puberty and Menarche: Current Research Trends

The age of menarche—the first menstrual period—has been declining globally over the past century, a phenomenon known as the secular trend in pubertal timing. Average age at menarche in high-income countries has decreased from approximately 17 years in the 19th century to 12-13 years today.

Early menarche (before age 12) is associated with increased risks of breast cancer, cardiovascular disease, type 2 diabetes, and adverse psychological outcomes. A cohort study of 1.2 million women found that each year of earlier menarche was associated with a 5% increased risk of premature death.

The menarcheal age is influenced by genetic, nutritional, environmental, and psychosocial factors. Twin studies estimate heritability of menarcheal age at 50-80%. Nutritional status is a primary determinant—higher body mass index (BMI) is consistently associated with earlier menarche.

Environmental endocrine-disrupting chemicals (EDCs) have emerged as potential contributors to declining menarcheal age. Exposure to phthalates, bisphenol A, and persistent organic pollutants during critical developmental windows may alter pubertal timing. Research in this area is rapidly expanding.

The psychosocial impact of early menarche is significant. Early maturing girls report higher rates of depression, anxiety, and body image concerns. They are also at increased risk for early sexual debut, substance use, and peer victimization. School-based menstrual health education programs have shown promise in mitigating these effects.

Delayed menarche (after age 15) or primary amenorrhea may indicate underlying conditions including hypothalamic amenorrhea, Turner syndrome, or congenital anomalies. Evaluation guidelines recommend investigation when menarche has not occurred by age 15 or when there are secondary signs of puberty without menarche by age 13.

The COVID-19 pandemic has been associated with changes in menstrual patterns. A survey of 2,800 menstruating individuals found that 20% reported changes in cycle length during the pandemic, with stress, lifestyle changes, and potential direct viral effects on reproductive organs proposed as mechanisms.

Indigenous and marginalized populations face distinct challenges related to puberty and menstrual health. Cultural taboos, limited access to healthcare, and inadequate culturally appropriate education contribute to disparities in menstrual health outcomes. Community-based participatory research approaches are increasingly being employed to address these gaps."""
    },
]


def seed():
    raw_dir = Path(__file__).parent / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)

    for doc in SEED_DOCUMENTS:
        filepath = raw_dir / doc["filename"]
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(doc["content"])
        print(f"  Created: {doc['filename']}")

    print(f"\nSeeded {len(SEED_DOCUMENTS)} documents in corpus/raw/")


if __name__ == "__main__":
    seed()
