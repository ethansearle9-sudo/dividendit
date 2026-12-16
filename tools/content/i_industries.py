"""Industry pages.

Buying-intent pages aimed at the sectors Dividend IT actually sells into:
Ethan's stated verticals (distribution, manufacturing, financial services)
combined with what the earlier ICP work proved out (medical human and
animal, FMCG, wealth managers, health and wellness).

Same rule as the location pages: each one has to make an argument that is
true of that industry and not transferable to the next. If the sector name
could be swapped out and the page still read correctly, it is thin.
"""

PARENT = ('Who We Serve', '/who-we-serve')


def ind(slug, name, **kw):
    d = dict(kind='service', slug=slug,
             pillar_note=('This is one example of a business model we work with. The four models, and what each one needs from IT, are on our <a href="/who-we-serve#models">who we serve</a> page.'), service_name=f'IT Support for {name}',
             card_kind='Industry', card_title=name,
             eyebrow='Who We Serve', trail=[PARENT, (name, '/' + slug)])
    d.update(kw)
    return d


PAGES = [

ind('it-support-distribution', 'Distribution and Wholesale',
    title="IT Support for Distribution and Wholesale Businesses",
    meta="IT support for distribution and wholesale, where an outage means an order is not placed and the product is not on the shelf.",
    card_desc="For distributors where an outage means orders are not placed and stock does not move.",
    h1="IT support for <em>distribution and wholesale</em>",
    lead="In distribution, an IT failure does not inconvenience you. It stops an order being placed, and your customer notices before you do. We support distributors and wholesalers of six people or more across the whole order-to-cash chain, email, ERP, stock and the EDI links into your customers, with cover outside office hours.",
    glance=[('Who this is for', 'Distributors and wholesalers of six people or more'),
            ('What is usually at stake', 'Order-to-cash: email, ERP, stock and the EDI links to customers'),
            ('The expensive incident', 'Payment diversion on supplier invoices'),
            ('How it works', 'Remote-first support with cover outside office hours')],
    problem_label='Why distribution is different',
    problem_h="The cost of an outage is not measured in downtime. It is measured in shelf space.",
    problem=[
        "Take a food brand selling through the main grocery chains. An email or server outage means a customer cannot place an order. On the face of it, that is a picking slip processed tomorrow instead of today.",
        "Follow it through and it is worse than that. The order is late, the product is not on the shelf, and the shopper buys a competitor instead. The retailer loses a sale. If it happens twice, the buyer starts asking whether there is a supplier whose system of delivery is more reliable. <strong>The business consequence runs far deeper than the operational one.</strong>",
        "Distribution also runs on routine payments to a lot of suppliers, which is precisely the environment invoice fraud is built for. Someone reads a mailbox quietly for weeks, waits for a real invoice, and sends a convincing request to change bank details. It is the single most expensive thing that routinely happens to businesses in this sector.",
        "And the systems that matter are rarely just email. Stock, ERP, EDI links into customers, warehouse scanners and the integrations between them all have to keep working together.",
    ],
    included_h="What matters in a distribution environment",
    included=[
        ("Order-to-cash kept running", "Email, ERP and the customer links treated as revenue infrastructure, with monitoring that notices before your customer does."),
        ("Payment fraud controls", "Multi-factor sign-in everywhere, email authentication so criminals cannot send mail that looks like yours, and a call-back rule on any change to bank details."),
        ("Cover outside office hours", "Picking, loading and despatch do not run nine to five. Incidents at five in the morning are normal here."),
        ("Backups that are tested", "If stock and order data is lost, the business stops. Restores are tested rather than assumed."),
        ("Integrations understood, not ignored", "EDI links and ERP connectors break quietly. Someone has to own them."),
        ("One predictable bill", "Per user, per month, tools included, rolling monthly."),
    ],
    steps_h="How we start with a distributor",
    steps=[
        ("Map what actually stops the business", "Not an asset list. Which systems, in what order, cost you orders when they fail."),
        ("Close the fraud gap first", "Sign-in protection and a payment verification habit, because that is where the money actually goes."),
        ("Prove the backups", "Restore from them. Until that happens they are a hope, not a control."),
        ("Take over the day to day", "Support, patching, monitoring and vendor chasing. Onboarded within 30 days."),
    ],
    value_h="What this is worth to a distribution business",
    value_intro="Reliability is not an IT metric here. It is a commercial position.",
    value=[
        ("It protects the listing", "Consistent delivery is why a buyer keeps you on the shelf. Technology failure is one of the few things that can quietly cost you that."),
        ("It protects the bank balance", "A single diverted supplier payment can exceed a year of what prevention costs."),
        ("It protects margin", "Manual workarounds during an outage cost labour you did not budget for."),
        ("It reads well to a buyer", "Distribution businesses are bought for their system of delivery. If that system is documented and well run, it is worth more."),
    ],
    fit=["You distribute or wholesale, with six or more staff.",
         "Orders arrive by email, EDI or a portal, and stop if those stop.",
         "You pay a lot of supplier invoices every month.",
         "Nobody in the business owns IT, or one person owns all of it."],
    faqs=[
        ("What is the biggest IT risk for a distribution business?",
         "Payment diversion, by a distance. Criminals get into a mailbox, read supplier conversations, and at the right moment send a convincing request to change bank details. A genuine invoice gets paid into a criminal account. It is far more common than ransomware and it targets exactly the routine supplier payments distribution runs on."),
        ("Do you support ERP and EDI systems?",
         "We keep the environment they run on healthy and we own the relationship with the vendors who support the applications themselves. We are not an ERP developer. What we do is make sure the servers, connections, backups and access controls underneath are right, and that when something breaks somebody is chasing it rather than you."),
        ("Our warehouse starts at 5am. Does support cover that?",
         "Yes. Cover outside office hours is the point of a team rather than one person. Despatch failing at five in the morning is a normal incident in this sector, not an edge case."),
        ("We already have an IT person. Is this still relevant?",
         "Usually yes, as co-managed. They keep the relationship with the business and stop being the only one who understands the integrations. You get cover for leave and out of hours and stop carrying single-person risk."),
        ("What does it cost?",
         "Per user, per month, tools included, depending on headcount and what is in place. Twenty minutes gives an honest number, and contracts roll monthly."),
    ],
    related=['outsourced-it', 'invoice-fraud', 'backup-dr'],
    cta_h="Twenty minutes on what actually stops your orders",
    cta_p="An honest read on where your order-to-cash chain is exposed, whether or not you work with us.",
),

ind('it-support-manufacturing', 'Manufacturing',
    title="IT Support for Manufacturing Businesses",
    meta="IT support for manufacturing, planned around production rather than imposed on it, with cover across every shift.",
    card_desc="For manufacturers where downtime is measured in lost production, not lost email.",
    h1="IT support for <em>manufacturing</em>",
    lead="Most IT providers plan maintenance around their week. In manufacturing that is how you end up patching during a production run. We plan ours around production instead, cover across shifts, and protect the production systems, the ERP behind them and the drawings and designs that are your intellectual property.",
    glance=[('Who this is for', 'Manufacturers of six people or more'),
            ('What is usually at stake', 'Production systems, the ERP behind them, and the drawings and designs'),
            ('The quiet risk', 'Intellectual property walking out, or being encrypted'),
            ('How it works', 'Maintenance planned around production, cover across shifts')],
    problem_label='Why manufacturing is different',
    problem_h="The constraint is not what you fix. It is when you are allowed to touch it.",
    problem=[
        "A manufacturer's IT estate has two halves that rarely get treated as one. There is the office side, which looks like any other business. And there is everything near the floor: machine controllers, the PCs that drive them, scanners, label printers and the ERP that ties production to orders.",
        "The second half is where generic IT support falls down. Those systems often run older software for good reasons, cannot simply be rebooted mid-run, and have maintenance windows dictated by production rather than by a support rota. A provider who patches on a schedule that suits them will eventually take a line down.",
        "There is a second exposure that owners under-price: the drawings, designs, tooling specifications and process knowledge. That is often worth more than the machinery. If it is encrypted by ransomware, or copied on the way out of the building by someone leaving, the loss is permanent and it is competitive.",
        "<strong>Manufacturing needs IT that is planned around the production calendar, and security that treats the design library as the asset it is.</strong>",
    ],
    included_h="What matters in a manufacturing environment",
    included=[
        ("Maintenance planned around production", "Patching and reboots scheduled to your calendar, not ours. Nothing touched mid-run without agreement."),
        ("The floor treated as part of the estate", "The PCs, scanners and controllers near production are in scope, not quietly excluded because they are awkward."),
        ("Design and process data protected", "Access limited to those who need it, movement of large volumes noticed, and leavers' access removed the day they leave."),
        ("Backups that are tested", "Proven by restoring from them, including the systems that would stop production."),
        ("Cover across shifts", "If you run two or three shifts, support has to match. One person does not cover that."),
        ("One predictable bill", "Per user, per month, tools included, rolling monthly."),
    ],
    steps_h="How we start with a manufacturer",
    steps=[
        ("Walk the floor, not just the server room", "Find what is actually connected, including the machines nobody lists as IT."),
        ("Agree the maintenance calendar", "Your production schedule decides when we touch things. Written down, so it is not renegotiated every month."),
        ("Secure the design library", "Access reviewed, protection in place, and alerting on bulk movement of files."),
        ("Take over the day to day", "Support, patching, monitoring, vendor chasing. Onboarded within 30 days."),
    ],
    value_h="What this is worth to a manufacturer",
    value_intro="A recurring saving is worth a multiple of itself when the business is valued.",
    value=[
        ("Downtime avoided is margin kept", "An hour of stopped production has a known cost. Most prevention costs less than one."),
        ("Recurring savings compound into value", "A five thousand a year saving on one system becomes roughly thirty thousand of enterprise value at a six times multiple, because recurring costs are capitalised when a business is sold."),
        ("The IP stays yours", "Protection against both encryption and quiet copying, which is the version that does not make the news."),
        ("It stands up to customer audits", "Larger customers increasingly audit their supply chain. Evidence of how you run security is a commercial asset."),
    ],
    fit=["You manufacture, with six or more staff.",
         "Stopped production has an immediate and measurable cost.",
         "You hold designs, drawings or process knowledge worth protecting.",
         "You have been patched or rebooted at a time that suited your provider, not you."],
    faqs=[
        ("Can you work around our production schedule?",
         "Yes, and it is the first thing we agree. Your production calendar decides maintenance windows, written down rather than renegotiated each month. Nothing on or near the line gets touched mid-run without agreement."),
        ("We have machines running older software that cannot be updated. Can you help?",
         "Yes, and that is normal in manufacturing. Where a system genuinely cannot be patched, the answer is to isolate it so a compromise elsewhere cannot reach it, control who can access it, and monitor it. Replacing it is rarely realistic and we will not pretend otherwise."),
        ("Is our intellectual property really at risk?",
         "Yes, in two ways that look very different. Ransomware encrypts it, which is loud and obvious. Someone copying the design library on their way to a competitor is quiet, and in our experience owners worry far less about it than they should."),
        ("Do you cover shift patterns?",
         "Yes. If you run two or three shifts, support needs to match, which is one of the clearest arguments for a team over a single hire. One person covers roughly a third of the week."),
        ("What does it cost?",
         "Per user, per month, tools included, depending on headcount and what is already in place. Twenty minutes gives an honest number. Contracts roll monthly."),
    ],
    related=['outsourced-it', 'backup-dr', 'do-i-need-an-it-manager'],
    cta_h="Twenty minutes on what would stop your line",
    cta_p="An honest read on where production is exposed and what to fix first.",
),

ind('it-support-financial-services', 'Financial Services and Wealth Management',
    title="IT Support for Financial Services and Wealth Firms",
    meta="IT support for financial services, wealth management and insurance firms, where a compromised mailbox is a client trust incident.",
    card_desc="For wealth, insurance and financial firms where IT should be invisible and security is client trust.",
    h1="IT support for <em>financial services and wealth</em>",
    lead="In a wealth or insurance business, a compromised mailbox is not an IT incident. It is a client trust incident, and it is the one you cannot undo. We support wealth managers, brokers and insurance firms of six people or more, protecting client data and payment instructions and keeping the evidence regulators and auditors ask for.",
    glance=[('Who this is for', 'Wealth managers, brokers, insurance and financial firms, six people or more'),
            ('What is usually at stake', 'Client data, client money instructions, and client confidence'),
            ('The expensive incident', 'A mailbox takeover used to redirect a client payment'),
            ('How it works', 'Remote-first support with evidence kept for regulators and auditors')],
    problem_label='Why financial services is different',
    problem_h="Your clients are not buying returns. They are buying the belief that you are careful.",
    problem=[
        "The people who bring in revenue in a financial firm should never think about IT. When it works, it is invisible. When it does not, advisers stop advising and start waiting, and that is expensive in a business where the product is attention and judgement.",
        "The more serious exposure is the mailbox. Client instructions, payment details and personal information move through it constantly. An attacker who gets in can read for weeks and then intervene once, at the moment a client is expecting to move money. The financial loss can usually be worked through. <strong>The damage to a client's belief that you are careful with their affairs is much harder to repair.</strong>",
        "And this sector gets asked to show its work. Regulators, auditors, professional indemnity insurers and institutional partners all now ask detailed questions about access control, backups and incident response. Answering well is routine if the evidence exists and painful if it does not.",
    ],
    included_h="What matters in a financial services environment",
    included=[
        ("Mailbox protection, taken seriously", "Multi-factor sign-in on every account without exception, conditional access rules, and alerting on the mailbox rule changes attackers use to hide."),
        ("Payment instruction controls", "A verification habit on any change to payment details, so no single email can move client money."),
        ("Evidence kept current", "Access reviews, backup tests and incident records retained, so a regulator, auditor or insurer question is answered from a folder."),
        ("Client data handled properly", "Access limited to who genuinely needs it, and leavers removed the day they leave."),
        ("IT that stays invisible", "Proactive support, so advisers are not waiting on a laptop."),
        ("One predictable bill", "Per user, per month, tools included, rolling monthly."),
    ],
    steps_h="How we start with a financial firm",
    steps=[
        ("Secure identity first", "Multi-factor sign-in everywhere, starting with directors, finance and anyone handling client instructions."),
        ("Agree the payment verification rule", "Written down and applied without exception, because the exception is how the loss happens."),
        ("Get the evidence in order", "Access reviews, backup testing and an incident plan, recorded rather than remembered."),
        ("Take over the day to day", "Support, patching, monitoring, vendor chasing. Onboarded within 30 days."),
    ],
    value_h="What this is worth to a financial firm",
    value_intro="Security here is a condition of doing business, not an overhead.",
    value=[
        ("It protects client confidence", "The asset you actually sell, and the one a breach damages most."),
        ("It answers the questionnaire", "Institutional partners and insurers ask before they commit. Good answers widen your options."),
        ("It keeps advisers advising", "Invisible IT means fee earners spend their time earning fees."),
        ("It stands up in due diligence", "Financial services businesses are bought and sold on the quality of their systems and records as much as their book."),
    ],
    fit=["You are a wealth, broking, insurance or financial firm of six people or more.",
         "Client instructions and client data move through email.",
         "Somebody asks you security questions you would rather answer from evidence.",
         "You want IT nobody in the firm has to think about."],
    faqs=[
        ("What is the biggest IT risk for a wealth or broking firm?",
         "Mailbox takeover used to redirect a payment. An attacker gets into an account, reads quietly until a client is expecting to transfer money, then intervenes with convincing timing. Multi-factor sign-in plus a verification habit on payment changes stops almost all of it."),
        ("Can you help with regulator and insurer questionnaires?",
         "Yes. We make sure the controls being asked about are genuinely running and we keep the evidence, so completing one is administrative rather than a scramble. We are not compliance consultants and we do not certify anything, so where you need formal compliance advice we will say so."),
        ("Do you offer ISO 27001?",
         "No. We do not offer ISO 27001 certification or readiness work. We structure security around the NIST Cybersecurity Framework and report against it, which covers most of what partners and insurers ask about."),
        ("Our advisers are often out of the office. Does that change anything?",
         "It raises the stakes on identity rather than location. Working from anywhere is fine when sign-in is properly protected, devices are managed and access is controlled. It is a problem when any of those are missing."),
        ("What does it cost?",
         "Per user, per month, tools included, depending on headcount and what is in place. Twenty minutes gives an honest number, and contracts roll monthly."),
    ],
    related=['outsourced-cyber', 'iam', 'email-interception-man-in-the-middle'],
    cta_h="Twenty minutes on where client trust is exposed",
    cta_p="An honest read on your sign-in, your mailbox protection and what you would tell a client if something went wrong.",
),

ind('it-support-medical', 'Medical, Healthcare and Life Sciences',
    title="IT Support for Medical, Healthcare and Life Sciences",
    meta="IT support for medical practices, device distributors and life sciences suppliers, where patient data carries the highest obligations.",
    card_desc="For medical practices, device distributors and life sciences suppliers.",
    h1="IT support for medical practices and life sciences",
    lead="Health data carries the strictest obligations in data protection law, and most practices and suppliers are running it on systems nobody has reviewed in years. We support practices, device distributors, animal health and life sciences suppliers of six people or more, and keep the evidence your audits and regulated customers ask for.",
    glance=[('Who this is for', 'Practices, device distributors, animal health and life sciences suppliers, six people or more'),
            ('What is usually at stake', 'Patient and clinical data, practice systems, and supply into regulated customers'),
            ('The obligation', 'Health data is special category data under GDPR'),
            ('How it works', 'Remote-first support with evidence kept for audits and customers')],
    problem_label='Why medical is different',
    problem_h="Every other sector asks what a breach would cost. Here you also have to ask who you must tell.",
    problem=[
        "Health data is not ordinary personal data. Under GDPR it is special category data, which carries higher obligations on how it is held and who may see it, and a breach brings notification duties that arrive on a clock rather than when convenient.",
        "That applies whether you are a practice holding patient records, a device distributor whose systems touch clinical information, or a supplier into pharma and medtech. The obligation follows the data, not the size of the business.",
        "Suppliers into the sector have a second problem. Regulated customers push their requirements down the chain, so a supplier security questionnaire eventually lands asking about access control, backup testing and incident response. For a business with no IT person, that document is a fire drill, and a weak answer can quietly cost a contract.",
        "There is also the practical reality. Practice management systems, imaging, and the specialist clinical software this sector runs on are often older, supported by a single vendor, and treated as untouchable. <strong>Untouchable is how systems end up unpatched for years.</strong>",
    ],
    included_h="What matters in a medical environment",
    included=[
        ("Access control that matches the obligation", "Who can see clinical data, reviewed rather than assumed, with leavers removed the day they leave."),
        ("Specialist systems kept safe", "Where clinical software cannot be patched or changed, it gets isolated and monitored instead of ignored."),
        ("Backups that are tested", "Clinical and patient records restored on a test basis, so you know they work before you need them."),
        ("A breach plan with the clock in mind", "Notification obligations run to a deadline. Knowing who does what in the first hour matters more here than almost anywhere."),
        ("Answers for supplier questionnaires", "The controls running and the evidence kept, so the next one is a form rather than a project."),
        ("One predictable bill", "Per user, per month, tools included, rolling monthly."),
    ],
    steps_h="How we start with a medical business",
    steps=[
        ("Find where clinical data actually lives", "Usually in more places than expected: the practice system, email, shared drives and somebody's laptop."),
        ("Tighten access", "Limit who can reach it, enforce multi-factor sign-in, and review the list properly."),
        ("Prove the backups", "Restore from them. Clinical records are the worst possible thing to discover you cannot recover."),
        ("Write the first hour down", "Who is called, who notifies, and in what order, because the deadline starts when you become aware."),
    ],
    value_h="What this is worth to a medical business",
    value_intro="Here the downside is regulatory and reputational as well as operational.",
    value=[
        ("It reduces a regulatory exposure", "Appropriate security is a legal requirement for special category data, not best practice."),
        ("It protects patient and customer confidence", "The thing a practice or supplier runs on, and the hardest thing to rebuild."),
        ("It protects contracts", "A good questionnaire answer keeps you on an approved supplier list."),
        ("It keeps clinics running", "Downtime in a practice is cancelled appointments, which is revenue and goodwill at once."),
    ],
    fit=["You are a practice, distributor or supplier in medical, animal health or life sciences, six people or more.",
         "You hold or touch patient or clinical data.",
         "You supply into regulated customers who ask questions.",
         "Nobody in the business owns IT, or one person owns all of it."],
    faqs=[
        ("Does GDPR treat health data differently?",
         "Yes. Health data is special category data, which means stricter conditions on holding and processing it and higher expectations of the security around it. A breach involving it also brings notification obligations that run to a deadline from the point you become aware."),
        ("Our practice management system is old and the vendor says do not touch it. What then?",
         "That is common and it is workable. Where a clinical system genuinely cannot be patched or changed, it gets isolated so a compromise elsewhere cannot reach it, access to it is tightly controlled, and it is monitored. Pretending it is fine because the vendor says so is the version that goes wrong."),
        ("We supply into pharma and medtech. Can you help with their questionnaires?",
         "Yes, and it is a common reason businesses in this sector call. We make sure the controls being asked about are genuinely in place and keep the evidence, so the questionnaire becomes an administrative task."),
        ("Do you work with veterinary and animal health businesses?",
         "Yes. The commercial shape is very similar: clinical records, practice systems, specialist software and distribution into a regulated chain."),
        ("What does it cost?",
         "Per user, per month, tools included, depending on headcount and what is in place. Twenty minutes gives an honest number, and contracts roll monthly."),
    ],
    related=['outsourced-cyber', 'cyber-risk-assessment', 'backup-dr'],
    cta_h="Twenty minutes on where clinical data is exposed",
    cta_p="An honest read on access, backups and what you would do in the first hour of a breach.",
),

ind('it-support-fmcg', 'FMCG and Food Producers',
    title="IT Support for FMCG and Food Producers",
    meta="IT support for food producers and FMCG brands, built around retailer supply chains, seasonal peaks and traceability.",
    card_desc="For FMCG brands and food producers supplying retail, where peaks are unforgiving.",
    h1="IT support for food producers and FMCG brands",
    lead="Retail does not accept that your systems were down. The order window closes, the promotion runs without you, and the shelf gets filled by someone else. We support FMCG brands and food producers of six people or more across retailer ordering, production records and traceability, with cover through promotional peaks and early starts.",
    glance=[('Who this is for', 'FMCG brands and food producers of six people or more'),
            ('What is usually at stake', 'Retailer ordering, production records and traceability data'),
            ('The hard constraint', 'Seasonal and promotional peaks that cannot slip'),
            ('How it works', 'Remote-first support with cover through peaks and early starts')],
    problem_label='Why FMCG is different',
    problem_h="Your calendar is set by someone else, and it does not move.",
    problem=[
        "An FMCG business does not control its own deadlines. Retailer ordering windows, promotional dates and seasonal peaks are fixed by customers whose scale means they do not reschedule. If your systems are down during a window, the window still closes.",
        "That creates a shape most IT providers handle badly. Demand is not even. There are weeks where an outage is survivable and weeks where an hour is not, and the provider needs to know which is which. A generic support arrangement treats every week the same.",
        "There is also traceability. Food producers have to be able to say what went into a batch and where it went, quickly, when asked. That data lives in systems, and if those systems or their backups fail, a recall becomes dramatically harder to manage at the exact moment you cannot afford it to be.",
        "<strong>What is needed is a provider who knows your calendar and treats peak weeks differently.</strong>",
    ],
    included_h="What matters in an FMCG environment",
    included=[
        ("Your peak calendar built into the plan", "Promotional and seasonal windows known in advance, with changes frozen around them."),
        ("Retailer links watched", "The ordering and EDI connections into your customers treated as revenue infrastructure."),
        ("Traceability data protected", "Batch and production records backed up and restorable, because a recall is the worst time to find out otherwise."),
        ("Early-start cover", "Production and despatch in this sector start early. Support has to be awake when they are."),
        ("Fraud controls on supplier payments", "High supplier volumes make payment diversion a live risk."),
        ("One predictable bill", "Per user, per month, tools included, rolling monthly."),
    ],
    steps_h="How we start with an FMCG business",
    steps=[
        ("Get your calendar", "Peaks, promotions and the windows that cannot move. This shapes everything else."),
        ("Secure the ordering chain", "The systems and links that carry retailer orders, monitored and protected first."),
        ("Prove the backups", "Including production and traceability records, tested by restoring them."),
        ("Take over the day to day", "Support, patching, monitoring, vendor chasing, planned around the calendar."),
    ],
    value_h="What this is worth to an FMCG business",
    value_intro="In this sector reliability is how you keep distribution, not just how you avoid annoyance.",
    value=[
        ("It protects the listing", "Repeated supply problems are how a brand loses shelf space to a competitor who delivers."),
        ("It protects the promotion", "A missed promotional window is revenue that does not come back and a retailer relationship that cools."),
        ("It makes a recall manageable", "Fast, accurate traceability is the difference between a controlled recall and an uncontrolled one."),
        ("It protects cash", "Payment diversion targets exactly the routine supplier payments this sector runs on."),
    ],
    fit=["You produce or brand FMCG or food products, with six or more staff.",
         "You supply retailers with fixed ordering windows.",
         "You have seasonal or promotional peaks that cannot slip.",
         "You need to answer traceability questions quickly."],
    faqs=[
        ("Can you work around our peak season?",
         "Yes, and it is the first thing we ask for. Peaks and promotional windows go into the plan, changes are frozen around them, and support is weighted towards the weeks where an hour actually matters."),
        ("Our day starts at 5am. Does support cover that?",
         "Yes. Early starts are normal in food and FMCG, and covering them is one of the clearest arguments for a team rather than one person."),
        ("How does this help with traceability and recalls?",
         "By making sure the systems holding batch and production records are properly backed up and genuinely restorable, and that access to them is controlled. We are not a food safety consultancy. We make sure the data you rely on is there and correct when you need it."),
        ("Is payment fraud a real risk for food producers?",
         "Yes. Any business paying a lot of supplier invoices by email is a target. A criminal reads a mailbox, waits for a real invoice and asks for bank details to be changed. Multi-factor sign-in and a call-back rule stop most of it."),
        ("What does it cost?",
         "Per user, per month, tools included, depending on headcount and what is in place. Twenty minutes gives an honest number, and contracts roll monthly."),
    ],
    related=['it-support-distribution', 'invoice-fraud', 'outsourced-it'],
    cta_h="Twenty minutes before your next peak",
    cta_p="An honest read on whether your ordering chain and your records would survive a bad week at the wrong time.",
),

ind('it-support-hospitality', 'Hotels and Hospitality',
    title="IT Support for Hotels and Hospitality Groups",
    meta="IT support for hotel and hospitality groups run from a central office: guest WiFi, staff roaming between properties, PMS and card payments.",
    card_desc="For hotel and hospitality groups with a central office and managers at every property.",
    h1="IT support for <em>hotels and hospitality groups</em>",
    lead="A hotel group is run from two places at once: a central office that owns finance, reservations and standards, and a small management team at every property who have to deliver on them tonight. We support hospitality groups with six or more central and management staff, so every property runs the same way, guests get WiFi that just works, and your people can walk into any of your hotels and carry on working.",
    glance=[('Who this is for', 'Hotel and hospitality groups with a central office and managers at each property'),
            ('What is usually at stake', 'Guest WiFi, the property management system, card payments and bookings'),
            ('The operating model', 'Central operations setting the standard, key managers running each site'),
            ('How it works', 'One standard across every property, supported remotely, around the clock')],
    problem_label='Why hospitality is different',
    problem_h="Your guests judge the WiFi before they judge the room.",
    problem=[
        "In most businesses, the network is something staff complain about. In a hotel, it is something guests review. Slow or patchy WiFi shows up in the stars you are rated on, and a guest who cannot connect at 11pm does not ring IT. They ring reception, and reception cannot fix it.",
        "Groups add a second problem. Finance, revenue and operations managers do not sit still. They move between properties all week, and every time they walk into another hotel they expect their laptop and phone to connect, find the printer and reach the systems they use, without a password on a sticky note at the front desk. In many groups, senior staff move from one property to the next every day. Seamless roaming was not a nice-to-have. It was how the group was run.",
        "Then there is the standard. Central operations sets how things should work, but each property has a handful of key managers and no IT person. If every hotel has drifted into its own set of devices, passwords and workarounds, the centre cannot see problems until a guest does.",
        "<strong>What a group needs is one design, rolled out the same way everywhere, and watched from the centre.</strong>",
    ],
    included_h="What matters in a hotel group",
    included=[
        ("Guest WiFi that is fast and separate", "Guest traffic kept apart from staff, payments and back-office systems, and sized for a full house, not a quiet Tuesday."),
        ("Staff roaming across every property", "One sign-in that works in any of your hotels, so managers moving between sites connect without asking anyone."),
        ("The same standard at every site", "Devices, networks and access built from one template, so the central team can see every property the same way."),
        ("Front-of-house systems protected", "The property management system, point of sale and card terminals kept up and kept apart from everything else."),
        ("Cover when hotels are busy", "Hotels run nights, weekends and holidays. Support has to as well."),
        ("One predictable bill", "Per user, per month, tools included, rolling monthly."),
    ],
    steps_h="How we start with a hotel group",
    steps=[
        ("Walk the properties", "Map what each hotel actually has: networks, access points, devices and who uses what."),
        ("Set one standard", "Agree the design with central operations: guest and staff networks, roaming, sign-in and what every site must have."),
        ("Roll it out property by property", "Starting with the site causing the most guest complaints, without disturbing occupied rooms."),
        ("Watch it from the centre", "Monitoring across every property, so problems are fixed before a guest or manager notices."),
    ],
    value_h="What this is worth to a hotel group",
    value_intro="In hospitality, technology shows up in revenue and reviews, not just in IT costs.",
    value=[
        ("It protects your ratings", "WiFi is one of the things guests mention most. Fixing it is one of the cheapest ways to protect your scores."),
        ("It gives managers their time back", "Senior people who move between properties work from any hotel the moment they arrive."),
        ("It makes the group easier to run", "One standard means the centre can see, compare and fix every property the same way."),
        ("It protects card payments", "Keeping card terminals and payment systems apart from guest and staff networks reduces your exposure if something goes wrong."),
    ],
    fit=["You run a group of hotels, lodges or hospitality venues from a central office.",
         "Each property has a few key managers and no IT person.",
         "Guest WiFi complaints show up in your reviews.",
         "Your managers move between properties and lose time connecting."],
    faqs=[
        ("Can you fix guest WiFi without replacing everything?",
         "Often, yes. Most poor hotel WiFi comes from access points in the wrong places, guest and staff traffic sharing one network, or an internet line that was sized years ago. We survey first and replace only what the survey says needs it. Where the internet line itself is the limit, we tell you and help you take it up with your provider."),
        ("What does seamless roaming between properties actually mean?",
         "A manager walks into any hotel in the group and their laptop and phone join the staff network on their own, with the same sign-in, and they can reach the same systems and printers. No asking reception for a password and no calling IT."),
        ("Do you support the property management system?",
         "We support everything around it: the devices, network, access and backups, and we deal with the vendor on your behalf when something breaks. The vendor still owns the software itself."),
        ("Our hotels never close. Does support?",
         "Yes. Hotels run nights, weekends and holidays, and the cover has to match. Agree with us which issues are urgent at 2am and which can wait for the morning."),
        ("What does it cost?",
         "Per user, per month, tools included, depending on headcount, properties and what is in place. Twenty minutes gives an honest number, and contracts roll monthly."),
    ],
    related=['outsourced-it', 'outsourced-cyber', 'backup-dr'],
    cta_h="Twenty minutes on your properties",
    cta_p="An honest read on guest WiFi, roaming between sites and whether every hotel is running to the same standard.",
),

ind('it-support-nonprofits', 'Non-Profits and Social Enterprises',
    title="IT Support for Non-Profits, Charities and Social Enterprises",
    meta="IT support for non-profits, charities and social enterprises, where every euro of overhead answers to a funder and beneficiary data must be protected.",
    card_desc="For non-profits and social enterprises, where overhead answers to funders.",
    h1="IT support for <em>non-profits and social enterprises</em>",
    lead="A non-profit is judged on how much of every euro reaches the people it serves. That makes IT an awkward line: too little and the organisation is exposed, too much and it looks like overhead. We support non-profits, charities and social enterprises of six people or more, with secure, sensible IT that funders can see is well spent.",
    glance=[('Who this is for', 'Non-profits, charities and social enterprises of six people or more'),
            ('What is usually at stake', 'Donor and beneficiary data, grant reporting and the trust of funders'),
            ('The operating model', 'Funded by grants and donors, often with programmes and staff spread across sites'),
            ('How it works', 'Remote-first support, priced per user, with discounts used where they exist')],
    problem_label='Why non-profits are different',
    problem_h="Your board and your funders read the IT line as overhead. Your beneficiaries need it to work anyway.",
    problem=[
        "Non-profits carry the same risks as any business, often with more sensitive data. Beneficiary records, donor details and safeguarding information are exactly the kind of data that does the most damage if it leaks, and the organisation's reputation is what keeps the funding coming.",
        "But the money is different. Grants are restricted, overhead is scrutinised and IT is usually bought one emergency at a time. The result is a patchwork: donated laptops, a mix of free and paid accounts, shared passwords and no one who owns the whole picture.",
        "The cost of software has also moved. Microsoft ended its free Microsoft 365 Business Premium grant for non-profits in 2025 and moved to discounted pricing, so many organisations are paying for licences they once got free, or running on cheaper plans without the security features they used to have.",
        "Larger non-profits and social enterprises often look like a group of businesses: several programmes or trading arms with a central office. In groups like these, the central team usually carries the IT for every programme. <strong>Getting that right meant one standard across the group, built to give funders and the board confidence.</strong>",
    ],
    included_h="What matters in a non-profit",
    included=[
        ("Beneficiary and donor data protected", "Who can see sensitive records, reviewed and controlled, with multi-factor sign-in on every account."),
        ("Licensing that fits the budget", "Non-profit discounts and the right plan for each role, so you are not paying for features nobody uses, or missing the ones you need."),
        ("One standard across programmes", "The same devices, access and security across every site, trading arm or programme."),
        ("Evidence for funders and boards", "Clear reporting on what is in place, so governance and funding reviews have an answer."),
        ("Volunteers and short-term staff handled", "Accounts that start and stop cleanly, so leavers lose access the day they go."),
        ("One predictable bill", "Per user, per month, tools included, rolling monthly. No surprises in the budget."),
    ],
    steps_h="How we start with a non-profit",
    steps=[
        ("Map what you have", "Accounts, licences, devices and where sensitive data actually lives."),
        ("Fix the exposure first", "Multi-factor sign-in, shared passwords removed and access to sensitive records tightened."),
        ("Right-size the licences", "Use the discounts available and put each person on the plan their role needs."),
        ("Take over the day to day", "Support, patching, monitoring and backups, with a plan the board can read."),
    ],
    value_h="What this is worth to a non-profit",
    value_intro="For a non-profit, good IT protects the mission as much as the organisation.",
    value=[
        ("It protects funding", "Funders and donors back organisations they trust. A data breach damages that faster than almost anything."),
        ("It turns IT into a planned cost", "One monthly figure that can go in a budget and a grant application, instead of a series of emergencies."),
        ("It frees programme staff", "People hired to deliver the mission stop losing hours to IT problems."),
        ("It stands up to scrutiny", "When a board or funder asks how data is protected, there is a clear answer."),
    ],
    fit=["You are a non-profit, charity or social enterprise of six people or more.",
         "You hold sensitive data about beneficiaries or donors.",
         "Your IT has been built one emergency or donation at a time.",
         "Nobody in the organisation owns IT, or one person does it on top of their real job."],
    faqs=[
        ("Do non-profits still get Microsoft 365 free?",
         "Not the full business plan. Microsoft ended its free Microsoft 365 Business Premium grant for non-profits in 2025 and replaced it with discounted pricing. Some free and discounted options remain, so it is worth checking each person is on the right plan rather than paying full price or going without security features."),
        ("Can IT support go in a grant application?",
         "Often it can, depending on the funder. A predictable per-user monthly cost is much easier to include in a budget or bid than a series of one-off repairs."),
        ("We have volunteers who come and go. How do you handle that?",
         "With a simple joiner and leaver process: accounts created with the access the role needs, and removed the day someone leaves. Volunteer accounts are one of the most common ways sensitive data ends up exposed."),
        ("Do you work with social enterprises that also trade?",
         "Yes. Social enterprises often look like a small group of businesses, with trading arms alongside programmes. We set one standard across all of them."),
        ("What does it cost?",
         "Per user, per month, tools included, depending on headcount and what is in place. Twenty minutes gives an honest number, and contracts roll monthly."),
    ],
    related=['outsourced-it', 'outsourced-cyber', 'cyber-risk-management'],
    cta_h="Twenty minutes on your organisation's IT",
    cta_p="An honest read on where beneficiary data is exposed and whether you are paying the right amount for licences.",
),
]


# Who We Serve hub (rewritten 16 Dec 2026). Leads with the owner-shareholder
# and Dividend IT's why / how / what, then the four operating models. Every grid is even
# (two equal columns, three equal cards, eight tiles in two rows of four).
_GC_SVG = (
    '<svg class="gc-fig" viewBox="0 0 320 320" role="img" aria-labelledby="gc-t gc-d">'
    '<title id="gc-t">Why, how and what</title>'
    '<desc id="gc-d">Three circles, one inside the other. Why sits at the centre, how around it, and what on the outside.</desc>'
    '<circle cx="160" cy="160" r="152" fill="#e8f4ef" stroke="#b7dac9" stroke-width="2"/>'
    '<circle cx="160" cy="160" r="104" fill="#b7dac9"/>'
    '<circle cx="160" cy="160" r="56" fill="#2d6a4f"/>'
    '<g font-family="DM Sans, sans-serif" font-weight="700" font-size="15" letter-spacing="2.5" text-anchor="middle">'
    '<text x="160" y="165" fill="#ffffff">WHY</text>'
    '<text x="160" y="87" fill="#1a1917">HOW</text>'
    '<text x="160" y="35" fill="#2d6a4f">WHAT</text>'
    '</g></svg>')

_SYSTEMS = '''<section class="blk alt" id="systems"><div class="wrap">
  <div class="head-c"><h2 class="h2">A business becomes valuable when it runs on systems, not heroics</h2>
  <p class="intro">That moment comes when your people, processes and technology are good enough that the business delivers without you holding every piece of it in your head. Get that right and three things happen at once.</p></div>
  <div class="grid3 g3s">
    <div class="card gc-card"><span class="k">1</span><h3>You get your time back</h3>
      <p>The business stops depending on you to remember, check and fix everything. Your days go back to the work only you can do, or to life outside it.</p></div>
    <div class="card gc-card"><span class="k">2</span><h3>You build something genuinely competitive</h3>
      <p>Work gets done the same way every time, faster and with fewer mistakes, so the business can win and keep customers on more than your personal effort.</p></div>
    <div class="card gc-card"><span class="k">3</span><h3>You create real, transferable value</h3>
      <p>A business that runs without you is one you can pass to the next generation, hand to an executive team to run as a dividend machine, or one day sell.</p></div>
  </div>
</div></section>
'''

_FIT = '''<section class="blk"><div class="wrap">
  <div class="head-c"><h2 class="h2">The owner we work for</h2>
  <p class="intro">You have spent twenty or thirty years building something real. Your technology has grown up alongside the business, one decision at a time, and nobody has ever looked at it the way a successor, a management team or a buyer will.</p></div>
  <div class="fit fit-even">
    <div class="yes"><h3>We are probably right for you if</h3><ul>
      <li>You own all or part of a business with six or more people.</li>
      <li>You want the business to deliver without you holding every piece of it in your head.</li>
      <li>Nobody senior owns IT, or one person does it on top of their real job.</li>
      <li>You want straight answers about risk, without the jargon or the scare stories.</li>
    </ul></div>
    <div class="no"><h3>We are probably not right for you if</h3><ul>
      <li>You have fewer than six people. Below that, the economics rarely work for either side.</li>
      <li>You see IT purely as a cost to cut, not a risk to manage.</li>
      <li>You only want the cheapest break-fix support and nothing more.</li>
      <li>You want a supplier to sell you products rather than a partner to own a plan.</li>
    </ul></div>
  </div>
</div></section>
'''

_GOLDEN = '''<section class="blk alt" id="why"><div class="wrap">
  <div class="head-c"><h2 class="h2">Why we do this, how we do it and what we do</h2>
  <p class="intro">Most IT providers start with what they sell. We start with why we exist, because that decides every piece of advice we give you. The story behind it is on our <a href="/about">about page</a>.</p></div>
  ''' + _GC_SVG + '''
  <div class="grid3 g3s">
    <div class="card gc-card"><span class="k">Why</span><h3>You should get the full value of what you built</h3>
      <p>We believe the owner who spent decades building a business should get its full value, however they choose to realise it.</p>
      <p>Too many never do. A risk nobody was watching takes it from them, or quietly takes it off the price.</p></div>
    <div class="card gc-card"><span class="k">How</span><h3>We run technology the way an owner would</h3><ul>
      <li>We answer to the owner, not the IT manager, in plain English.</li>
      <li>We manage cyber as a business risk, with a recognised framework (NIST), not with fear.</li>
      <li>We judge every decision twice: what it costs, and what it does to what the business is worth.</li>
      <li>We have no product to push. Cloud, on site or a mix, whatever drives the value of the business.</li>
    </ul></div>
    <div class="card gc-card"><span class="k">What</span><h3>We find where the business is losing time, money or safety, and fix it</h3><ul>
      <li><strong>Review.</strong> How the business runs today: your processes, your uptime and your cyber security.</li>
      <li><strong>Map.</strong> Where it is not working, and what that costs you, in plain English.</li>
      <li><strong>Build and run.</strong> A better way of working, run for you so it keeps paying back.</li>
    </ul></div>
  </div>
</div></section>
'''

_BUYER = '''<section class="blk"><div class="wrap">
  <div class="head-c"><h2 class="h2">Three questions that decide what your business is worth</h2>
  <p class="intro">Whoever takes the business on next, whether family, an executive team or a buyer, will look at your technology the way they look at your accounts. Their questions come down to three things, and they are the same three ways a cyber attack hurts a business.</p></div>
  <div class="grid3 g3s">
    <div class="card"><span class="tick">1</span><h3>Can the business keep trading?</h3>
      <p>If your systems were locked tomorrow, how long before orders, production or client work stopped, and how quickly could you recover? The <a href="/downtime-calculator">downtime calculator</a> puts a figure on it.</p></div>
    <div class="card"><span class="tick">2</span><h3>Is the data under control?</h3>
      <p>Where customer, staff and financial data lives, who can reach it, and what you would have to report if it leaked. Our guide to <a href="/data-breach-notification">data breach notification</a> covers the rules.</p></div>
    <div class="card"><span class="tick">3</span><h3>Could money go to the wrong account?</h3>
      <p>Payment fraud is the one cyber risk every business shares. Ten quick questions in the <a href="/payment-fraud-check#check">payment fraud check</a> show how exposed you are.</p></div>
  </div>
  <p class="after">None of this calls for panic. It calls for someone to manage it as a business risk, with a framework a board, a successor or a buyer will recognise. Our guide, <a href="/cyber-risk-management">Cyber Risk Without the Panic</a>, sets out how.</p>
</div></section>
'''

_MODELS = '''<section class="blk alt" id="models"><div class="wrap">
  <div class="head-c"><h2 class="h2">Four ways a business runs, and what each needs from IT</h2>
  <p class="intro">We do not start with your sector. We start with how the business makes its money, because that decides what breaks first, what it costs when it does and what we protect first. Most businesses fit one of these four models, and some fit two.</p></div>
  <div class="grid2 models">
    <article class="card model"><div class="mhead"><span class="k">Model 1</span><h3>Supply chain operators</h3><p>Distributors, manufacturers and food producers. Revenue depends on orders going in and product going out.</p></div><div class="mrow"><span class="ml">What breaks</span><p>Ordering, the ERP, the EDI links to customers and the production line. When systems stop, product stops.</p></div><div class="mrow"><span class="ml">What it costs</span><p>Lost orders and idle shifts from the first hour, and customers who may not wait. The <a href="/downtime-calculator">downtime calculator</a> puts a figure on it.</p></div><div class="mrow"><span class="ml">What we do</span><p>Protect order-to-cash and production first, test recovery against the hours you can afford to lose and plan changes around shifts and the order cycle.</p></div><div class="mrow mex"><span class="ml">For example</span><p><a href="/it-support-distribution">Distribution and wholesale</a> <a href="/it-support-manufacturing">Manufacturing</a> <a href="/it-support-fmcg">FMCG and food</a></p></div></article>
    <article class="card model"><div class="mhead"><span class="k">Model 2</span><h3>Trust-based firms</h3><p>Advisory, financial and clinical firms. The value sits in client relationships and the data that comes with them.</p></div><div class="mrow"><span class="ml">What breaks</span><p>Confidence. A compromised mailbox, a leaked client file or a diverted payment does more damage than a day of downtime.</p></div><div class="mrow"><span class="ml">What it costs</span><p>Client and regulator trust, a deadline to report the breach and reputational harm that lasts long after the incident.</p></div><div class="mrow"><span class="ml">What we do</span><p>Lock down identity and email, verify every payment instruction, know where client data lives and keep the evidence a regulator or buyer will ask for.</p></div><div class="mrow mex"><span class="ml">For example</span><p><a href="/it-support-financial-services">Financial services and wealth</a> <a href="/it-support-medical">Medical and life sciences</a></p></div></article>
    <article class="card model"><div class="mhead"><span class="k">Model 3</span><h3>Multi-site operators</h3><p>Groups run from a central office, with managers at every location. The standard has to hold at every site.</p></div><div class="mrow"><span class="ml">What breaks</span><p>Consistency. Each site drifts into its own setup, and people cannot work when they move between sites.</p></div><div class="mrow"><span class="ml">What it costs</span><p>The customer experience at the site that fails, and central staff time spent fixing the same problem in different places.</p></div><div class="mrow"><span class="ml">What we do</span><p>One standard across every site, run from the centre, with access that follows people between locations and every site monitored as one estate.</p></div><div class="mrow mex"><span class="ml">For example</span><p><a href="/it-support-hospitality">Hotels and hospitality</a></p></div></article>
    <article class="card model"><div class="mhead"><span class="k">Model 4</span><h3>Mission-funded organisations</h3><p>Non-profits, charities and social enterprises. Every euro of overhead answers to a funder, a donor or a board.</p></div><div class="mrow"><span class="ml">What breaks</span><p>Funder and donor confidence, when overhead creeps up or beneficiary data is not properly protected.</p></div><div class="mrow"><span class="ml">What it costs</span><p>Funding at renewal time, and the trust of the people the organisation exists to serve.</p></div><div class="mrow"><span class="ml">What we do</span><p>A predictable cost per person, licences matched to each role using the discounts available, protected beneficiary and donor data, and reporting a board can rely on.</p></div><div class="mrow mex"><span class="ml">For example</span><p><a href="/it-support-nonprofits">Non-profits and social enterprises</a></p></div></article>
  </div>
  <p class="after c">If your business is not in the examples, that is not a no. The model matters more than the sector label: a logistics firm runs like a supply chain operator, and an accountancy practice like a trust-based firm.</p>
  <p class="after c">Whichever model fits, every client gets the same baseline: a service desk, monitoring and patching, a security standard aligned to the NIST Cybersecurity Framework, backup and recovery that has actually been tested, and a named person who owns the plan rather than just the tickets. Pricing is per user, per month, with tools included, on a rolling monthly contract.</p>
</div></section>
'''

PAGES.append(dict(
    kind='hub', slug='who-we-serve',
    faqs=[
        ("Who does Dividend IT work for?",
         "Owners and shareholders of businesses with six or more people in Ireland and the UK, most often people who have spent decades building the business and want it to run on systems rather than on them, whether they keep it, hand it on or sell it. We answer to the owner, not the IT manager."),
        ("Why does IT matter to what a business is worth?",
         "Because whoever takes the business on next checks it, whether that is family, an executive team or a buyer. They want to know the business can keep trading if its systems fail, that its data is under control and that money cannot be diverted by fraud. Problems found late tend to slow a handover or come off the price, so it pays to fix them years before."),
        ("What is Dividend IT's why, how and what?",
         "Why: the owner who spent decades building a business should get its full value, however they choose to realise it: keeping it, handing it on or selling it. How: we answer to the owner in plain English, manage cyber as a business risk with the NIST framework, and judge every technology decision by its cost and its effect on value. What: we review how the business runs today (processes, uptime and cyber security), map where it is not working and what that costs, then build a better way of working and run it."),
        ("Why do you group businesses by how they run rather than by industry?",
         "Because the sector label says little about what breaks. A distributor and a food producer share one problem: when systems stop, product stops. A wealth manager and a medical practice share another: a breach damages client trust before it damages operations. We look at how the business makes its money, then decide what to protect first, when maintenance can happen and what the cover has to look like."),
        ("What are the four business models you work with?",
         "Supply chain operators, where revenue depends on product moving. Trust-based firms, where the value sits in client relationships and data. Multi-site operators, run from a central office with managers at every location. Mission-funded organisations, where overhead answers to funders. If your business is not in our examples, the model usually still fits, and some businesses fit two."),
        ("What size of business do you work with?",
         "Six people or more. Below that the economics rarely work for either side. There is no real upper limit: larger businesses that have their own IT team often bring us in alongside it, for cyber security, projects or cover."),
    ],
    card_kind='Who We Serve', card_title='Who We Serve',
    card_desc='The business owners we work for, why we do it, and the four business models we know best.',
    title="Who We Serve: IT and Cyber Security for Business Owners",
    meta="Dividend IT works for owners of businesses with six or more people who want full value for what they built: IT, AI and cyber security, run the way an owner would.",
    eyebrow='Who We Serve',
    h1='For the owner who built the business and wants its <em>full value</em>',
    sub='We work for business owners and shareholders, usually people who have put decades into a company of six people or more. We run IT, AI and cyber security so the business runs on systems instead of on you, whether you plan to keep it, hand it on or sell it.',
    trail=[('Who We Serve', '/who-we-serve')],
    blocks=[_SYSTEMS, _FIT, _GOLDEN, _BUYER, _MODELS],
    groups=[],
))
