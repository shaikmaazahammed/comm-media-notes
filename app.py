import streamlit as st

st.set_page_config(
    page_title="Comm & Media Science — BGE Exam Notes",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── Custom CSS ──────────────────────────────────────────────
st.markdown("""
<style>
    .main { padding-top: 1rem; }
    .topic-header {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
        color: white;
        padding: 1.5rem 2rem;
        border-radius: 12px;
        margin-bottom: 1.5rem;
    }
    .q-card {
        background: #f8f9fa;
        border-left: 4px solid #4a6fa5;
        border-radius: 0 8px 8px 0;
        padding: 1rem 1.25rem;
        margin-bottom: 1rem;
    }
    .key-term {
        background: #e8f0fe;
        color: #1a56db;
        padding: 2px 8px;
        border-radius: 4px;
        font-weight: 600;
    }
    .example-box {
        background: #f0fdf4;
        border-left: 3px solid #22c55e;
        padding: 10px 14px;
        border-radius: 0 6px 6px 0;
        margin: 8px 0;
        font-size: 0.9rem;
    }
    .warn-box {
        background: #fffbeb;
        border-left: 3px solid #f59e0b;
        padding: 10px 14px;
        border-radius: 0 6px 6px 0;
        margin: 8px 0;
        font-size: 0.9rem;
    }
    .ref-box {
        color: #6b7280;
        font-size: 0.8rem;
        font-style: italic;
        margin-top: 10px;
    }
    .stExpander > div > div { padding: 0 !important; }
</style>
""", unsafe_allow_html=True)

# ── Data ─────────────────────────────────────────────────────
TOPICS = {
    "📡 1. Communication Theory": [
        {
            "q": "Explain the major theoretical approaches to interpersonal communication — symbolic interactionism, expectation violations theory, and interpersonal deception — with practical examples.",
            "a": """
**Symbolic Interactionism** (Mead, Blumer): Humans respond not to things directly but to the *meanings* they assign to them. Meanings arise through social interaction and are modified through interpretation.

Three core principles:
- Humans act toward things based on the **meaning** those things have for them
- Meanings are derived from **social interaction** with others
- Meanings are handled and modified through an **interpretive process**

> 🌍 *Example: A thumbs-up is approval in Western culture but offensive in some others. The gesture has no intrinsic meaning — meaning is socially constructed.*

---

**Expectation Violations Theory (EVT)** — Judee Burgoon: Explains how people react when others violate expectations around personal space, touch, or nonverbal behaviour. Violations are not inherently negative — a violation from a high-reward communicator may be interpreted positively.

Three elements:
- **Expectation** — what we predict based on social norms
- **Violation** — the deviation from expectation
- **Violation valence** — whether it is positive or negative, depending on the communicator's reward value

> 💼 *Example: A respected manager stands unusually close while complimenting your work. If liked → positive. If disliked → threatening.*

---

**Interpersonal Deception Theory (IDT)** — Buller & Burgoon: Deception is a dynamic, interactive process. Deceivers and detectors adapt throughout an interaction.

Key ideas:
- Deceptive communication involves **leakage** — unintentional cues (blinking, hesitation, higher pitch)
- Detectors are often poor at spotting lies (accuracy ≈ 54%)
- The interaction is **strategic** — deceivers manage information while detecting suspicion

> 💡 *Example: In a job interview, a candidate exaggerating experience monitors the interviewer's reactions and adjusts their story accordingly.*
""",
            "ref": "Griffin, Em, Andrew Ledbetter & Glenn Sparks: A first look at communication theory, pp. 56–70. McGraw Hill, 2023"
        },
        {
            "q": "What are the main characteristics of group communication and why are they relevant to problem-solving and decision-making? Explain social influence and conformity.",
            "a": """
**Group communication** involves three or more people sharing a common purpose. Groups develop norms, roles, and structures.

Key characteristics:
- **Interdependence** — members rely on each other for goals
- **Shared norms** — unwritten rules governing behaviour
- **Roles** — task roles (idea generator), maintenance roles (harmonizer), dysfunctional roles (blocker)
- **Cohesion** — emotional bond holding the group together

---

**Groupthink** (Janis, 1972): A highly cohesive group prioritises harmony over critical thinking → poor decisions.
> *Classic example: NASA Challenger disaster — engineers who raised concerns were overruled.*

---

**Social influence** operates through two routes:
- **Normative influence** — conforming to be liked/accepted (public agreement, private disagreement)
- **Informational influence** — conforming because you believe the group has better information

**Conformity** (Asch, 1951): Participants gave obviously wrong answers about line lengths when the group (confederates) gave wrong answers. ~75% conformed at least once.

> 💼 *Business application: Team members may not challenge a manager's flawed idea (conformity), leading to poor outcomes. Nominal group technique (private ideas first) produces better results.*
""",
            "ref": "Dainton, Marianne & Elaine D. Zelley: Applying Communication Theory for Professional Life, pp. 141–156. Sage, 2023"
        },
        {
            "q": "Describe the characteristics of verbal and non-verbal communication. List concrete examples in business communication.",
            "a": """
**Verbal communication** uses words — spoken or written — to convey meaning. It is rule-governed, culturally learned, and:
- **Arbitrary** — words have no natural connection to what they represent
- **Ambiguous** — words can mean different things
- **Abstract** — words stand in for concepts
- **Culturally relative** — meaning varies by culture

Five functions: Informative, Persuasive, Expressive, Social, Directive.

---

**Non-verbal communication (NVC)** includes everything except words:

| Category | Definition | Example |
|----------|------------|---------|
| Kinesics | Body movement | Nodding, crossed arms |
| Proxemics | Use of space | Hall's four zones: intimate (0–45cm), personal (45–120cm), social (1.2–3.6m), public (3.6m+) |
| Paralinguistics | Tone, pitch, rate | Speaking slowly = confidence |
| Haptics | Touch | Firm handshake |
| Chronemics | Time | Keeping someone waiting = power signal |

---

**Business examples:**
- ✅ Firm handshake → signals confidence
- ✅ Maintaining eye contact in negotiation → signals honesty
- ✅ Sitting at head of table → signals authority
- ✅ Rushed email with typos → signals low priority given to the recipient
- ⚠️ NVC is culturally variable — nodding means "no" in Greece and Bulgaria

> 🔑 *Exam tip: Always acknowledge cultural context when discussing NVC.*
""",
            "ref": "DeVito, Joseph A.: The Interpersonal Communication Book, pp. 129–158. Pearson Education, 2016"
        }
    ],

    "📺 2. Media Theory": [
        {
            "q": "Describe the history of media effects research from Bullet Theory to the Encoding/Decoding Model.",
            "a": """
**1. Bullet Theory / Hypodermic Needle Model (1920s–30s)**
The most simplistic model. Media messages were "injected" directly into a passive audience, producing uniform and powerful effects. Developed in context of WWI propaganda and mass media rise.
> *Orson Welles' 1938 "War of the Worlds" radio broadcast — widely (and exaggeratedly) cited as proof.*

---

**2. Two-Step Flow Theory** (Katz & Lazarsfeld, 1955)
Media does not directly influence the masses. **Opinion leaders** consume media, then pass interpretations on through personal interaction. Reduced the perceived power of mass media.

---

**3. Uses & Gratifications Theory (1970s)**
Shifted focus: what do people DO with media? Audiences are active and use media to satisfy needs:
- Information, Identity, Integration, Entertainment, Escape

---

**4. Agenda-Setting Theory** (McCombs & Shaw, 1972)
Media does not tell people *what to think*, but **what to think about.** Topics given media prominence become publicly important.

---

**5. Cultivation Theory** (Gerbner, 1970s)
Heavy TV viewing shapes perception of social reality. Heavy viewers believe the world is more dangerous — **"mean world syndrome."**

---

**6. Encoding/Decoding Model** (Stuart Hall, 1980) ← Most important for exams
Media messages are **encoded** with a preferred meaning, but **decoded** by audiences in three ways:

| Reading | Description |
|---------|-------------|
| **Dominant/hegemonic** | Reader accepts the preferred meaning fully |
| **Negotiated** | Reader accepts some elements, modifies others |
| **Oppositional** | Reader rejects the preferred meaning entirely |

> 🌍 *Example: A news report encoding immigration as a threat. Dominant reader accepts it. Negotiated reader sees complexity. An immigrant reader may read it as hostile and biased.*
""",
            "ref": "Street, John: Mass Media, Politics and Democracy, pp. 80–99. Palgrave, 2001"
        },
        {
            "q": "Describe the communication-as-transmission and communication-as-ritual models. Assess moral panics and media scandals as media rituals.",
            "a": """
**Transmission Model** (Shannon & Weaver, 1948)
Communication = transmitting information from sender to receiver.
Formula: Source → Encoder → Channel → Decoder → Receiver (+ noise)
Treats communication as efficient, measurable, technical information transfer.

---

**Ritual Model** (James Carey, 1975/1992)
Communication is not about transmitting facts — it is about **maintaining society in time**. Reading a newspaper is not about learning facts — it is a ritual confirming membership in a shared culture.

| Dimension | Transmission | Ritual |
|-----------|-------------|--------|
| Goal | Send information across space | Draw people together in fellowship |
| View of communication | Technical, linear | Ceremonial, cultural |
| Analogy | Sending a telegram | Attending a religious service |

---

**Moral Panics** (Stan Cohen, 1972)
A disproportionate, media-amplified societal reaction to a perceived threat from a **folk devil** (labelled group).

Stages:
1. Something/someone defined as a threat
2. Media presents it in simplistic, symbolic way
3. Moral authorities pronounce diagnoses
4. Authorities respond (new laws, policies)
5. Panic recedes or leads to social change

> 📰 *Examples: "Video nasties" (1980s UK), rave/drug panic (1990s), immigration panic (2015 Hungary/Europe).*

---

**Media scandals as rituals**: Scandals reaffirm collective moral boundaries. When a politician is exposed, the media creates a ritual of condemnation → repentance → punishment, reinforcing community norms.
""",
            "ref": "Carey, James W.: Communication as Culture, pp. 13–68. Routledge, 1992"
        },
        {
            "q": "What makes an event newsworthy? What are the main criteria for newsworthiness?",
            "a": """
**Newsworthiness** = the qualities that make an event worth reporting. Journalists apply implicit and explicit criteria — called **news values** — when selecting stories.

**Galtung & Ruge (1965) — Classic News Values Framework:**

| News Value | Meaning |
|------------|---------|
| **Threshold** | Event must be significant enough to warrant coverage |
| **Unambiguity** | Clearer events are more newsworthy |
| **Meaningfulness** | Cultural proximity/relevance to the audience |
| **Consonance** | Fits existing media narratives and expectations |
| **Unexpectedness** | Surprising or rare events attract attention |
| **Continuity** | Running stories stay in the news |
| **Composition** | Editors balance a mix of story types |
| **Elite nations/persons** | Powerful countries and famous people get priority |
| **Negativity** | Bad news is more newsworthy than good news |
| **Entertainment** | Emotional, dramatic, human-interest stories |

> 💡 *Example: A small school fire might not make national news. But if a celebrity's child attends, or it happens during a debate on school safety — it becomes newsworthy through multiple criteria.*

> ⚠️ *Critical note: News values reflect and reinforce existing power structures. They systematically privilege stories about elite, Western actors — a major critique of mainstream journalism.*
""",
            "ref": "McNair, Brian: The Sociology of Journalism, pp. 61–81. Arnold, 1998"
        }
    ],

    "💻 3. Digital Communication": [
        {
            "q": "How do technological determinists and social constructivists describe the relationship between communication technology and society? Net optimists vs. pessimists?",
            "a": """
**Technological Determinism**
Technology is the primary driver of social change. Technologies shape human behaviour and social structures — humans are largely passive recipients.

Key theorist: **Marshall McLuhan** — *"The medium is the message"* — the form of technology, not its content, shapes society.

---

**Social Constructivism**
Technology does not determine society — **society shapes technology**. Technologies are designed, adopted, resisted, and repurposed by humans according to social, political, and economic interests.

> 💡 *Example: The internet. A determinist says it changes society inevitably. A constructivist says how it is designed (surveillance capitalism, paywalls, net neutrality) reflects political choices made by powerful actors.*

---

**Net Optimists** (positive effects of digitalisation):
- Democratises access to information
- Enables global communication and citizen empowerment
- Creates new economic opportunities
- Enables distributed collaboration (Wikipedia, open-source)
- *Examples: Arab Spring, Wikipedia, open-source software*

**Net Pessimists** (negative effects):
- Increases surveillance and erosion of privacy
- Widens inequality (digital divide)
- Enables addiction, misinformation, and disinformation
- Monopolisation by Big Tech
- Erodes democratic discourse
- *Key thinkers: Evgeny Morozov (The Net Delusion), Shoshana Zuboff (The Age of Surveillance Capitalism)*

> 🔑 *Balanced position for the exam: Most scholars adopt **soft determinism** — technologies enable and constrain certain behaviours, but social actors retain agency in shaping outcomes.*
""",
            "ref": "Kovarik, Bill: Revolutions in Communication, pp. 1–11 & 267–270. Bloomsbury, 2011"
        },
        {
            "q": "Describe the major milestones of the history of the internet. What is the difference between Web 1.0 and Web 2.0?",
            "a": """
**Key milestones in internet history:**

| Year | Milestone |
|------|-----------|
| 1969 | **ARPANET** — US Defense Dept creates packet-switching network |
| 1971 | First email sent |
| 1983 | **TCP/IP protocol** adopted — foundation of the modern internet |
| 1989 | **WWW invented** — Tim Berners-Lee at CERN (HTML, URLs, HTTP) |
| 1993 | **Mosaic browser** — makes the web accessible to the general public |
| 1994–99 | Dot-com boom |
| 2004 | **Web 2.0** term coined by Tim O'Reilly |
| 2022 | EU Digital Services Act — platform regulation |

---

**Web 1.0 vs Web 2.0:**

| Feature | Web 1.0 ("Read-only") | Web 2.0 ("Read-write") |
|---------|----------------------|----------------------|
| Period | 1991–2004 | 2004–present |
| Content | Created by developers only | User-generated content |
| Users | Passive consumers | Prosumers (producers + consumers) |
| Pages | Static HTML | Dynamic, interactive |
| Business model | Advertising banners | Platform data economy |
| Examples | Early Yahoo, company websites | Facebook, YouTube, Wikipedia |

> 💡 *Web 3.0 (emerging): Decentralised (blockchain), AI-driven personalisation, semantic web — still contested and developing.*
""",
            "ref": "Kovarik, Bill: Revolutions in Communication, pp. 271–273. Bloomsbury, 2011"
        },
        {
            "q": "How would you describe the main features of the informational / network society? What were the three main reasons behind its rise?",
            "a": """
**Manuel Castells' Network Society**
We have moved from an industrial society (energy + manufacturing) to an **informational society** where information processing and knowledge generation are the primary sources of productivity and power.

**Key features:**
- **Networks as basic social structure** — not institutions or hierarchies, but flexible, decentralised networks
- **Flows** — power organised around flows of capital, information, technology, images — not fixed locations
- **Timeless time** — digital technology collapses traditional time structures (24/7 news, instant transactions)
- **Space of flows** — dominant social activities transcend local geography

---

**Three main drivers behind the rise of the network society:**

**1. The IT Revolution (1970s)**
Microprocessors, personal computers, and telecommunications created the infrastructure for networked communication at scale.

**2. Economic Restructuring**
Crisis of industrial capitalism (1970s) pushed businesses toward flexible, global, decentralised production — requiring networks.

**3. Cultural/Social Movements (1960s–70s)**
Counter-culture movements challenged hierarchy, valued autonomy and decentralisation, and freedom of information — values that became embedded in internet culture.

> 💡 *Today's example: Uber has no factories, no inventory — it is a pure network connecting drivers and riders through flows of data. This IS the network society.*
""",
            "ref": "Castells, Manuel: The Rise of the Network Society, pp. 93–152. Wiley-Blackwell, 2010"
        }
    ],

    "🏢 4. Corporate Communication": [
        {
            "q": "Describe crisis communication — its importance, function, purpose, actors, and messages. Present a crisis plan: elements, how and when to use it.",
            "a": """
**Crisis communication** = strategies and messages an organisation uses when facing a sudden event threatening its reputation, operations, or stakeholders.

Types of crises: Natural, Accidental (product defect), Intentional (cyberattack), Reputational (executive scandal).

**Purpose:**
- Protect organisational reputation
- Maintain public trust
- Coordinate internal and external responses
- Minimise damage and restore normal operations
- Comply with legal and regulatory requirements

**Key actors:** Spokesperson, Crisis management team (legal, PR, operations, HR), Media/journalists, Regulators, Employees, Customers/public.

---

**Five core principles:**
1. **Speed** — respond within the first hour ("golden hour")
2. **Accuracy** — only say what you know to be true
3. **Empathy** — acknowledge harm sincerely
4. **Consistency** — all spokespersons say the same thing
5. **Transparency** — do not hide, minimise, or lie

---

**Crisis plan elements:**
- Risk assessment — what crises could this organisation face?
- Crisis team structure — who is responsible for what
- Communication protocols — who speaks, through which channels, when
- Key messages — pre-approved templates for likely scenarios
- Stakeholder mapping — who needs to be informed and how
- Media management procedures — press release templates, press conference rules
- Post-crisis evaluation — lessons learned

---

**SCCT (Coombs):** Response strategy based on responsibility level:
- Low responsibility → Deny
- Medium → Diminish
- High responsibility → Rebuild (most apology)

> 🏆 *Gold standard case: Johnson & Johnson Tylenol poisoning (1982) — immediate recall, full transparency, public safety above profit. Rebuilt trust within a year.*
""",
            "ref": "Fearn-Banks, Kathleen: Crisis Communications: A Casebook Approach, pp. 15–21 & 56–75. Routledge, 2017"
        },
        {
            "q": "Describe and analyse the main elements of a PR campaign. What is the role of research and evaluation? What are the main PR tools and methods?",
            "a": """
**Public Relations (PR)** = the planned, sustained effort to establish and maintain mutual understanding between an organisation and its publics. *(Chartered Institute of PR)*

---

**RACE Model of PR Campaign Planning:**

| Stage | Description |
|-------|-------------|
| **R**esearch | Environmental scanning, audience analysis, situation audit |
| **A**ction/Planning | Objectives, strategies, target audiences, messages |
| **C**ommunication | Executing the plan through chosen channels |
| **E**valuation | Measuring outcomes against objectives |

---

**Role of Research:**
PR without research is guesswork. Research identifies:
- Who target audiences are
- What they already think (baseline attitudes)
- Which channels they use
- Who the key opinion leaders are

Types: Primary (surveys, interviews, focus groups) and Secondary (media monitoring, social listening).

**Role of Evaluation — three levels:**
1. **Output** — press releases sent, events held (activity measure)
2. **Outtake** — audience awareness and attitude change
3. **Outcome** — behaviour change, business impact (sales, reputation scores)

---

**Main PR tools and methods:**
- 📰 **Media relations** — press releases, press conferences, media briefings
- ✍️ **Content creation** — case studies, white papers, corporate blogs, video
- 📱 **Social media** — owned channels, influencer partnerships
- 🎪 **Events** — product launches, community events, trade shows
- 📣 **Internal communications** — employee newsletters, intranets
- 🌱 **CSR** — sustainability reports, community programs
- 🏛️ **Lobbying** — government and regulatory affairs
- 🚨 **Crisis communication** — (see topic above)
""",
            "ref": "Tench, Ralph & Stephen Waddington: Exploring Public Relations and Management Communication, pp. 175–232. Pearson, 2021"
        },
        {
            "q": "What is corporate identity and its main types? What are reputation management and corporate branding? Why does reputation matter?",
            "a": """
**Corporate Identity** = the set of visual, verbal, and behavioural elements through which an organisation presents itself to all stakeholders.

**Birkigt & Stadler Model — Three dimensions:**
1. **Symbolism** — visual identity: logo, colours, typography, packaging
2. **Communication** — what the organisation says (advertising, PR, annual reports)
3. **Behaviour** — what the organisation actually does *(most powerful and credible)*

---

**Three identity strategy types:**

| Type | Description | Example |
|------|-------------|---------|
| **Monolithic** | One strong identity across everything | Apple, BMW, Google |
| **Endorsed** | Subsidiaries linked to visible parent | Nestlé + KitKat |
| **Freestanding** | Subsidiaries with fully independent brands | Procter & Gamble (Tide, Ariel, Gillette — not visibly linked) |

---

**Corporate Reputation** = what stakeholders think of you, based on accumulated experience and comparison with competitors. You cannot directly control it — you earn it.

**Why reputation matters:**
- Attracts and retains talent (employer brand)
- Builds customer loyalty and willingness to pay a premium
- Provides a "reputational buffer" in crises (strong reputation = faster recovery)
- Reduces regulatory scrutiny
- Attracts investors

**Corporate Branding** vs. product branding: Corporate branding applies branding discipline to the whole organisation — the company itself is the brand. Crucial in B2B, employer branding, and reputation management.

> 💡 *Volkswagen Dieselgate (2015): Severely damaged reputation despite strong branding. Recovery required genuine behavioural change — not just communication.*
""",
            "ref": "Tench, Ralph & Stephen Waddington: Exploring Public Relations and Management Communication, pp. 244–258. Pearson, 2021"
        }
    ],

    "🌍 5. Intercultural Communication": [
        {
            "q": "What is culture, and how do you define the term?",
            "a": """
**Culture** = a learned, shared system of knowledge, beliefs, values, attitudes, and behavioural norms that members of a group use to make sense of the world and coordinate social life. Culture is **not innate** — it is transmitted through socialisation, education, language, and ritual.

**Key definitions:**
- **Tylor (1871):** "That complex whole which includes knowledge, belief, art, morals, law, custom and any other capabilities and habits acquired by man as a member of society."
- **Hall:** Culture IS communication — the way a group selects, transmits, stores, and processes information.

---

**Schein's Iceberg Model — three levels:**
1. **Artifacts** (visible) — symbols, food, clothes, architecture, language
2. **Values** — what is good/bad, right/wrong
3. **Assumptions** (deepest, unconscious) — beliefs about reality (hardest to change)

---

**Hofstede's Cultural Dimensions** *(essential framework)*:

| Dimension | Description | High | Low |
|-----------|-------------|------|-----|
| Power Distance | Acceptance of unequal power | India, Malaysia | Denmark, Sweden |
| Individualism | Individual vs. group identity | USA, UK | Japan, China |
| Masculinity | Competitiveness vs. caring | Japan, Slovakia | Sweden, Norway |
| Uncertainty Avoidance | Tolerance for ambiguity | Greece, Portugal | Singapore, Jamaica |
| Long-term Orientation | Future rewards vs. immediate | China, Japan | USA, Australia |
| Indulgence | Enjoyment of life vs. restraint | Mexico, Sweden | Pakistan, Egypt |

> 🇮🇳→🇭🇺 *Personal example: India has high power distance and collectivism; Hungary is more individualist with moderate power distance — explains differences in classroom dynamics, decision-making styles, and workplace norms.*
""",
            "ref": "Neuliep, James W.: Intercultural Communication: A Contextual Approach, pp. 8–22. Sage, 2020"
        },
        {
            "q": "List some cultural differences in non-verbal communication. What is culture shock and what are its stages?",
            "a": """
**Cultural differences in NVC:**

| NVC Category | Cultural Variation |
|-------------|-------------------|
| **Eye contact** | Direct = honesty in West; avoiding superior's gaze = respect in Japan/Asia |
| **Touch** | Latin/Arab cultures = high-contact; Northern European/East Asian = low-contact |
| **Proxemics** | Arabs and Latin Americans stand much closer in conversation than Northern Europeans |
| **Gestures** | Thumbs up = OK in USA; offensive in Iran. "OK" ring = obscene in Brazil and Turkey |
| **Silence** | Awkward in Western cultures; comfortable and respectful in Japan and Finland |
| **Head movements** | Nodding = "yes" in most cultures; = "no" in Bulgaria and Greece |
| **Facial expressions** | Some (happiness, disgust) are universal (Ekman); many are culturally learned |

---

**Culture Shock** (Oberg, 1960) = anxiety and disorientation experienced when encountering an unfamiliar culture.

**Four stages:**

**1. 🌟 Honeymoon**
Everything feels exciting, exotic, and interesting. The new culture seems fascinating and positive. Duration: days to weeks.

**2. 😤 Frustration / Crisis**
Differences feel irritating, confusing, or hostile. Homesickness, withdrawal, stereotyping of the new culture. This is the hardest stage.

**3. 🔄 Adjustment**
Gradually developing strategies to cope. Beginning to understand the new culture's logic and values.

**4. ✅ Adaptation / Mastery**
Feeling comfortable in both cultures. Bicultural competence — able to function effectively in the new culture while retaining home identity.

> 💡 *Reverse culture shock: Many people also experience culture shock when returning home after a long time abroad — the home country feels strange because the person has changed.*
""",
            "ref": "Neuliep, James W.: Intercultural Communication: A Contextual Approach, pp. 250–286 & 413–420. Sage, 2020"
        },
        {
            "q": "How does a multicultural environment influence employees? What are the most important aspects for management to consider in a multicultural organisation?",
            "a": """
**Effects on employees in multicultural workplaces:**

**Positive effects:**
- Exposure to diverse perspectives → increases creativity and problem-solving (the "diversity bonus" — Scott Page)
- Greater empathy and cultural intelligence development
- Access to larger, more diverse professional networks

**Challenges:**
- Communication barriers (language, directness style)
- Potential for misunderstanding and conflict
- In-group/out-group dynamics
- Cultural clashes around work norms (punctuality, hierarchy, directness)

---

**Hall's High-Context vs. Low-Context Communication** *(essential framework)*:

| Dimension | High-Context | Low-Context |
|-----------|-------------|------------|
| Meaning in... | Context, relationship, nonverbal cues | Words themselves |
| Communication style | Implicit, indirect | Explicit, direct |
| Examples | Japan, China, Arab countries, India | Germany, USA, Scandinavia |
| Business implication | "No" may never be said directly | Everything stated explicitly |

---

**Key management considerations:**

- 🧠 **Cultural Intelligence (CQ)** — managers need awareness, knowledge, and cross-cultural skills
- 🤝 **Inclusive leadership** — ensuring all employees feel valued regardless of background
- 📋 **Clear communication norms** — explicit expectations to reduce ambiguity
- ⚖️ **Conflict management** — understanding direct vs. indirect conflict resolution styles
- 📚 **Intercultural training** — for all employees, especially managers
- ✅ **Equitable HR policies** — culturally neutral promotion, evaluation, and recruitment

> 💼 *Example: A German-managed team with Indian, Hungarian, and Chinese members: Germans expect direct feedback and punctuality; Indians may use indirect communication; Chinese may prioritise group harmony. A culturally aware manager adapts to each context.*
""",
            "ref": "Schmidt, Walace V. et al.: Communicating Globally. Intercultural Communication and International Business, pp. 41–61. Sage, 2000"
        }
    ],

    "⚖️ 6. Communication Ethics and Law": [
        {
            "q": "What is ethics? What are the main objectives and mechanisms of journalistic self-regulation?",
            "a": """
**Ethics** = the branch of philosophy concerned with right and wrong, good and bad, justice and virtue. It provides frameworks for deciding how one ought to act.

**Key ethical theories:**

| Theory | Core idea | Journalism example |
|--------|-----------|-------------------|
| **Deontological (Kant)** | Actions are right/wrong in themselves, regardless of consequences | Journalists must tell the truth — even if it causes harm |
| **Consequentialism / Utilitarianism (Mill)** | Actions are right if they produce the greatest good for the most people | A journalist might suppress a story if publishing causes more harm than benefit |
| **Virtue ethics (Aristotle)** | Focus on the character of the person | What would a person of good character do? |

---

**Journalistic ethics — core values:**
- **Truth and accuracy**
- **Independence** (from government and commercial interests)
- **Impartiality**
- **Accountability**
- **Minimising harm**

---

**Journalistic Self-Regulation mechanisms:**

| Mechanism | Description | Example |
|-----------|-------------|---------|
| **Press councils** | Independent bodies that receive and adjudicate complaints | UK's IPSO, Hungarian Press Council |
| **Codes of ethics** | Professional standards set by journalist associations | SPJ code (USA) |
| **Ombudsmen** | Internal media critics handling reader complaints | The Guardian readers' editor |
| **Editorial standards** | Internal style guides and editorial guidelines | BBC Editorial Guidelines |
| **Transparency** | Corrections policies, sourcing standards, conflict-of-interest declarations | |

> ⚠️ *Limitation: Self-regulation lacks teeth — editors can ignore rulings, there are no fines. The Leveson Inquiry (UK, 2012) after phone-hacking showed the failures of self-regulation.*
""",
            "ref": "Frost, Chris: Media Ethics and Self-Regulation, pp. 1–58. Longman, 2000"
        },
        {
            "q": "What are the recurring elements of most codes of journalism ethics?",
            "a": """
Most codes of journalism ethics, across different countries and organisations, share a common core. Despite cultural and legal variation, these elements recur:

---

**1. Truth and Accuracy**
Journalists should report only what they believe to be true, verify facts before publication, and correct errors promptly. Accuracy is the foundation of credibility.

**2. Independence**
Free from political, commercial, and personal interests that could bias reporting. No conflicts of interest (gifts, payments, personal relationships with subjects).

**3. Fairness and Impartiality**
Presenting all sides of a story. Giving individuals named in stories the opportunity to respond. Distinguishing clearly between fact and opinion.

**4. Minimising Harm**
Being sensitive to the potential harm of publishing — especially regarding vulnerable individuals, children, victims of crime or trauma. The human cost of a story must be weighed.

**5. Accountability**
Journalists are accountable to their audience. Corrections are published. Editorial processes are transparent. Journalists should be willing to explain their decisions.

**6. Confidentiality of Sources**
Protecting the identity of sources promised anonymity — even under legal pressure. Source protection is a cornerstone of investigative journalism.

**7. Privacy**
Balancing the public interest in disclosure against individuals' right to private life. A politician's affair may be private — unless it affects their public duties.

**8. Avoiding Discrimination**
Not reinforcing prejudice based on race, gender, religion, sexuality, or disability.

---

> 🇭🇺 *Hungarian context: Press freedom in Hungary has declined significantly — Reporters Without Borders ranks Hungary among the lowest-ranked EU member states in press freedom.*

> ⚠️ *Key tension: The public's right to know vs. individual right to privacy — ethics codes help journalists navigate these dilemmas but do not always resolve them.*
""",
            "ref": "Frost, Chris: Media Ethics and Self-Regulation, pp. 117–167. Longman, 2000"
        },
        {
            "q": "What are the regulatory dilemmas of the digital revolution and the limits of communication rights?",
            "a": """
The digital revolution has created regulatory challenges that traditional communication law — designed for print and broadcast — was not built to handle.

---

**Key regulatory dilemmas:**

**1. Jurisdiction**
The internet is global; law is territorial. Who regulates a US-based platform hosting hate speech targeting Hungarian users? The EU's GDPR attempts this by applying EU law to any service processing EU citizens' data.

**2. Platform vs. Publisher Liability**
Are platforms (Facebook, YouTube) responsible for user-posted content?
- **Section 230 (USA):** Platforms have immunity
- **EU Digital Services Act (2022):** Large platforms must actively moderate harmful content

**3. Misinformation and Disinformation**
Who decides what is false? Regulation of false speech risks enabling censorship. Platforms use fact-checkers and algorithmic content moderation — both controversial.

**4. Right to be Forgotten vs. Right to Information**
CJEU ruling (2014, Google Spain case): EU citizens can request removal of search results about them. But this conflicts with the public's right to information and journalistic record.

**5. Algorithmic Speech**
When algorithms determine what content users see, they shape public discourse. Should algorithms be regulated? Made transparent? Audited?

**6. Encryption and Surveillance**
Governments want access to encrypted communications (crime, terrorism); privacy advocates argue encryption is a fundamental right.

---

**Limits of communication rights:**
Freedom of expression is NOT absolute. International human rights law (Article 19, ICCPR) allows restrictions that are:
1. **Provided by law** (must have a legal basis)
2. **Pursuing a legitimate aim** (national security, public order, rights of others)
3. **Necessary and proportionate** (the least restrictive means)

---

> 🇪🇺 *EU Digital Services Act (2022) and AI Act (2024) represent Europe's landmark attempt to regulate platform power and AI-generated content — with global implications.*
""",
            "ref": "Oster, Jan: Media Freedom as a Fundamental Right, pp. 24–45, 102–105 & 145–189. Cambridge University Press, 2015"
        }
    ]
}

# ── Sidebar ──────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 📚 BGE Exam Notes")
    st.markdown("Communication & Media Science")
    st.divider()
    search = st.text_input("🔍 Search topics...", placeholder="e.g. Hofstede, encoding...")
    st.divider()
    st.markdown("**Topics**")
    selected = st.radio(
        "",
        ["All topics"] + list(TOPICS.keys()),
        label_visibility="collapsed"
    )
    st.divider()
    st.markdown(f"""
    <div style='font-size:0.8rem;color:#6b7280'>
    📊 6 topics • 18 questions<br>
    50+ key concepts • 15+ theories
    </div>
    """, unsafe_allow_html=True)

# ── Main content ─────────────────────────────────────────────
st.markdown("""
<div class='topic-header'>
    <h1 style='margin:0;font-size:1.8rem'>📚 Communication & Media Science</h1>
    <p style='margin:4px 0 0;opacity:0.8'>BGE Oral Exam — Complete Study Notes</p>
</div>
""", unsafe_allow_html=True)

# Filter topics based on sidebar selection and search
topics_to_show = TOPICS if selected == "All topics" else {selected: TOPICS[selected]}

for topic_name, questions in topics_to_show.items():
    # Apply search filter
    if search:
        filtered_qs = [q for q in questions if search.lower() in q["q"].lower() or search.lower() in q["a"].lower()]
        if not filtered_qs:
            continue
    else:
        filtered_qs = questions

    st.subheader(topic_name)

    for i, qobj in enumerate(filtered_qs):
        with st.expander(f"Q{i+1}: {qobj['q']}", expanded=(search != "")):
            st.markdown(qobj["a"], unsafe_allow_html=True)
            st.markdown(f"<div class='ref-box'>📖 {qobj['ref']}</div>", unsafe_allow_html=True)

    st.divider()

# Footer
st.markdown("""
<div style='text-align:center;color:#9ca3af;font-size:0.8rem;padding:2rem 0'>
    Good luck with your oral exam! 🎓
</div>
""", unsafe_allow_html=True)
