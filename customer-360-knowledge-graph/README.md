# Customer 360 as a knowledge graph

A small, runnable customer knowledge graph built from the ideas behind Oracle Fusion Customer Data Management: the party model, contact points, consent, source systems and survivorship. It uses W3C standards only (RDF, SHACL, SPARQL) and plain Python, with no database to install.

It's the companion to [Chapter 8: Customer 360 as a Knowledge Graph](https://veniltirou.github.io/lead-to-revenue-storyboard/customer-360-knowledge-graph/) in the [Oracle CX Storyboard Series](https://veniltirou.github.io/lead-to-revenue-storyboard/docs/), which has the illustrated story and a 9-minute narrated video. The customer is **Route 66 Automobiles**, a client of the fictional ABC Corporation.

## What it shows, in one minute

| Question a business asks | Where the answer comes from |
|---|---|
| Who is this customer, really, and where did that record come from? | `queries/02-lineage.rq`: three source records, their match scores, and which source won each attribute (with a 0–100 confidence) |
| Everything we know about the customer in one place | `queries/01-customer-360.rq`: sites and purposes, contacts, owner, sales team, opportunities, subscription, asset, service requests, invoices |
| Can our AI assistant email Ray a marketing message? | `queries/03-can-james-email-ray.rq`: walks person → role → channel → consent. Email: opted out. Phone: allowed. |
| Is this an active customer, a churned one, or a lost prospect? | `queries/04-customer-status.rq`: one governed definition, written as a rule, for every team |
| Any signs the customer might leave? | `queries/05-churn-signals.rq`: open SRs, late and overdue invoices, open opportunities |
| **Across all my customers, who needs a call this week, and how do I reach them?** | `queries/06-who-needs-a-call.rq`: picks Route 66 (open high-severity SR, late payment; call Ray on his phone) and leaves Berkley Automobiles out (healthy) |
| Is the data good enough to trust? | `shapes.ttl`: eight SHACL rules. One real problem is planted for you to find. |

## Why a graph, when Oracle already has a customer 360?

Oracle Sales already gives a salesperson a customer 360 **for one account**. The Redwood account page shows contacts, each phone and email's OK or Do Not preference, open service requests, assets, and (once linked to the back office) orders, subscription products and invoices.

This graph does three things that page isn't built for:

1. **Questions across all customers.** "Who needs a call this week?" means checking every account. Query 6 answers it in one go.
2. **Data from more than one system, with one agreed meaning.** "Needs a call" joins Sales, Service, Subscription and Billing data, using one definition every team signs up to, written where a machine can use it.
3. **Answers an AI assistant can explain.** The assistant doesn't guess. It follows the graph and can say why: "open high-severity SR, late payment, Ray prefers phone."

## Run it

You need Python 3.10 or later.

```bash
pip install -r requirements.txt
python run.py
```

No Python on your machine? Open this repository in a **GitHub Codespace** (green Code button → Codespaces) and run the same two commands in its terminal.

`python run.py --strict` exits with code 1 when validation fails, which is how you'd use it in an automated pipeline.

## The files

| File | What it is | Analogy from CDM |
|---|---|---|
| `ontology.ttl` | The vocabulary: classes (Organization, Person, ContactPoint…) and the properties that connect them | The data model behind the Customer Hub |
| `data.ttl` | The customers, written with that vocabulary | The records themselves |
| `shapes.ttl` | SHACL rules that valid data must pass | Required fields and import validations |
| `queries/*.rq` | SPARQL questions asked of the graph | Reports and saved searches |
| `run.py` | Loads everything, validates, runs every query | The scheduled process that ties it together |

## Walkthrough

### 1. Everything is a triple

RDF stores facts as three-part sentences: **subject → property → object**. Turtle (`.ttl`) is the readable way to write them.

```turtle
ex:route66 c360:hasSite ex:route66-lakewood .
#  subject   property      object
```

`a` means "is a", `;` means "same subject, next property", `.` ends the statement. Every name is a URL behind a short prefix (`c360:`, `ex:`), so names from different systems never collide.

### 2. The contact relationship is a node

In a spreadsheet, Ray would be a row on the Route 66 account. Here, **Ray the person** and **Ray as Route 66's general manager** are different nodes:

```turtle
ex:ray-at-route66 a c360:ContactRelationship ;
    c360:contact   ex:ray ;
    c360:contactOf ex:route66 ;
    c360:hasContactPoint ex:ray-email , ex:ray-phone .
```

His work email belongs to the role, so if Ray changes jobs, the email stays with Route 66 and Ray's own record stays clean. Oracle's party model works the same way: a relationship can itself be a party. In graph terms this is called *reification*.

### 3. Lineage and survivorship are data, not a black box

Each source record points *into* the golden record. Each surviving attribute says where it came from:

```turtle
ex:rec-erp-r66 c360:resolvedInto ex:route66 ; c360:matchScore 97 .

ex:decision-r66-name a c360:AttributeDecision ;
    c360:survivingValue "Route 66 Automobiles, Inc." ;
    c360:wonFrom ex:rec-dnb-r66 ;
    c360:confidence 95 .
```

So anyone, or any AI agent, can ask "why does the record say this?" and get an answer.

### 4. SHACL catches what shouldn't be there

```turtle
shp:ContactPointShape a sh:NodeShape ;
    sh:targetClass c360:ContactPoint ;
    sh:property [ sh:path c360:hasPreference ; sh:minCount 1 ;
                  sh:message "No consent recorded for this contact point. ..." ] .
```

Run the project and it reports exactly one problem: Marcus Bell's email came from the legacy CRM with no consent captured. Until someone records a preference, nothing should use it.

### 5. SPARQL asks questions by pattern

```sparql
?rel c360:contact ?p ; c360:hasContactPoint ?cp .
OPTIONAL { ?cp c360:hasPreference ?pref .
           ?pref c360:purpose c360:Marketing ; c360:consentStatus ?status . }
```

You describe the shape of the answer and the engine finds every match. This is what "grounding an agent with graph context" means in practice: before an assistant drafts anything, it retrieves this path and can explain its answer.

## Try it yourself

Each exercise is a small edit to `data.ttl`, then `python run.py` again. All four have been tested.

1. **Fix the consent gap.** Give Marcus's email a preference:
   ```turtle
   ex:marcus-email a c360:EmailContactPoint ;
       c360:value "marcus.bell@route66autos.example" ;
       c360:hasPreference ex:marcus-email-svc .

   ex:marcus-email-svc a c360:ContactPreference ;
       c360:purpose c360:Service ;
       c360:consentStatus c360:OptIn .
   ```
   Validation now says *every rule passed*.
2. **Break a confidence score.** Change `c360:confidence 90` to `120`. SHACL rejects it (the range is 0 to 100).
3. **Break a subscription.** Set SUB-1866's end date to `"2026-06-30"`, before its start. SHACL catches it.
4. **Win back a customer.** Change Pikes Peak's subscription from `c360:Expired` to `c360:Active`. Query 4 moves them from *Churned customer* to *Active customer*, and Queries 5 and 6 start tracking them. Query 6 even flags them for a call (their subscription's end date falls inside its six-month window) but finds no contact with an OK channel. No query was changed, only the data.

## What's Oracle, and what's my design

Checked against Oracle's documentation in December 2026.

| In this project | Basis in Oracle Fusion |
|---|---|
| Organization and person parties; contacts; phone and email contact points; addresses with types such as bill-to and ship-to | Oracle's party model (Trading Community Architecture) and the Sales account and contact records |
| A relationship that is itself a party (`ContactRelationship` as a node) | Oracle's Trading Community Architecture guide (E-Business Suite). Fusion inherits the party model. |
| Contact preferences: OK, Do Not, or unknown (the default) | Oracle Sales contact preferences for calling and email |
| Source system and source system reference on every record | Oracle CDM source system setup, for organization (account) and person (contact) data |
| Survivorship: choose the master record, then each attribute's value; source confidence per source system **per attribute**, 0 to 100 (default 0) | Oracle CDM Set Master Record and Set Attribute Value rules ("Survivorship Rules") and Manage Source System Confidence |
| Match scores of 92, 97 and 100 | Above a score threshold of 90. Oracle sets the threshold per match configuration, from 0 to 100; its topics show different defaults (90 in one, 50 in another), so ABC sets 90 explicitly |
| James as account owner, Jeff on the sales team | The account owner field and the Show Team command on the Redwood account record |
| **The ontology, attribute decisions as nodes, SHACL rules, the status and "needs a call" definitions, the agent queries** | **My own design**, built on those ideas. Not an Oracle feature. |

**One deliberate difference from Oracle.** In Oracle Sales, when a contact's preference is unknown you can still call or email them. This project's SHACL rule is stricter: a contact point with no recorded preference is flagged, and shouldn't be used for outreach until consent is captured. That's a policy choice (some companies require explicit consent), not Oracle's behaviour.

Oracle Fusion stores this data in relational tables, not in a graph. This project shows how the same model reads as a graph, and what that makes possible.

## Deliberately left out (next steps)

- **A graph database.** The graph lives in memory here. Next: load the same Turtle files into a triple store (such as GraphDB or Stardog) or model it as a labelled property graph in Neo4j.
- **A real language model.** Query 3 is the retrieval step an assistant would run. Next: pass its result to a language model as grounded context (GraphRAG), alongside vector search over SR text.
- **A lakehouse semantic layer.** The status definitions are SPARQL here. Next: publish the same definitions as governed metrics on Databricks or Snowflake.
- **Identity resolution itself.** Match scores are given, not computed. Next: compute them from the source records.

## About the data

Everything is fictional. ABC Corporation, Route 66 Automobiles, Pikes Peak Auto Group, Mesa Ridge Motors and every person are invented for the storyboard series. The D-U-N-S number, the `.example` emails and the 555 phone number are deliberately fake. Not affiliated with or endorsed by Oracle Corporation.

© 2026 Venil Tirou.
