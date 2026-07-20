# Build Your Own AI Training Assistant
## Founding Cohort Plan

**Working offer:** Build Your Own AI Training Assistant in 30 Days  
**Audience:** Technically curious, self-coached cyclists  
**Format:** Four-week live build cohort  
**Founding price:** $197 one-time  
**Initial cohort size:** 10–15 participants

---

## 1. Strategic Goal

Validate whether self-coached cyclists will pay to build a personalised AI training assistant that:

- connects to their Strava data
- understands their goals and constraints
- retains useful training context
- reviews completed activities
- produces an automated weekly summary
- helps them reflect on and organise their training

This is not a course on sports science or a promise of professional coaching.

The product being sold is a guided technical build that helps participants create a useful personal training assistant.

---

## 2. Core Offer

### Offer name

**Build Your Own AI Training Assistant in 30 Days**

### Promise

> Connect your Strava data to an AI assistant that understands your goals, remembers your training context, and automatically reviews your week.

### Target customer

Technically curious, self-coached cyclists who:

- already use Strava
- experiment with ChatGPT, Claude, or similar tools
- want more personalised insight from their training data
- enjoy building or configuring useful systems
- do not want to start from a blank page
- are comfortable following guided technical instructions

### What the offer is not

This offer is not:

- professional cycling coaching
- medical advice
- a guaranteed training plan
- a commercial SaaS product launch
- a course on acquiring users
- a promise to replace a qualified coach

---

## 3. Validation Targets

The first cohort is successful if it achieves:

- **10 paid participants**
- **At least 6 participants completing a working assistant**
- **At least 3 strong testimonials or case studies**
- **Clear evidence of which features and workflows participants value most**
- **Evidence that at least some participants would pay more for advanced help**

Revenue is useful, but completion and participant outcomes are the main proof.

---

## 4. Founding Cohort Format

### Duration

Four weeks

### Delivery

- one live build session each week
- one live office hour each week
- private group support channel
- templates, prompts, architecture diagrams, and setup guides
- reference implementation
- session recordings

### Support boundaries

Included:

- group troubleshooting
- clarification of course materials
- debugging common setup problems
- review of participant workflows
- help adapting templates

Not included:

- unlimited private support
- bespoke application development
- custom integrations outside the course stack
- one-to-one coaching
- individual training prescriptions

---

## 5. Participant Outcome

By the end of the cohort, each participant should have an assistant that can:

1. access or retrieve relevant Strava activity data
2. store an athlete profile containing goals, constraints, and preferences
3. retain useful long-term and short-term context
4. review recent activities
5. generate a weekly training summary
6. run the weekly review on a schedule
7. deliver the result through a chosen channel
8. operate within clear limits around health, medical, and coaching advice

The assistant does not need to be a commercial-grade product.

It needs to be useful, repeatable, and understandable by the participant who built it.

---

## 6. Reference Architecture

The reference build should include:

### Data source

- Strava
- Strava MCP where suitable
- direct API access only if required for reliability or missing functionality

### Intelligence layer

- an LLM such as ChatGPT, Claude, or another suitable model
- clearly structured system instructions
- task-specific prompts
- explicit boundaries and uncertainty handling

### Memory

- athlete profile
- goals
- constraints
- preferred training style
- recent training context
- recent feedback
- previous weekly summaries

### Storage

A simple storage option suitable for the target audience, such as:

- structured files
- lightweight database
- hosted table or document store
- another low-complexity persistent store

### Automation

- scheduled weekly job
- optional daily or post-activity workflow
- failure logging
- retry or recovery guidance
- basic cost controls

### Delivery

One or more of:

- email
- messaging app
- dashboard
- document
- chat interface

---

## 7. Curriculum

## Week 1: Define the Assistant

### Outcome

Participants define what their assistant should know, what it should do, and where its boundaries sit.

### Topics

- defining the job of the assistant
- setting a useful scope
- identifying athlete goals
- identifying schedule and lifestyle constraints
- choosing desired outputs
- establishing tone and communication style
- creating an athlete profile
- defining what the assistant must not claim or do

### Deliverables

- assistant brief
- athlete profile
- initial system prompt
- first manual interaction

---

## Week 2: Connect and Interpret Strava

### Outcome

Participants connect their training data and generate their first useful activity review.

### Topics

- Strava MCP setup
- authentication and permissions
- retrieving recent activities
- understanding available activity fields
- selecting useful metrics
- identifying missing context
- structuring activity data for the LLM
- avoiding overinterpretation of incomplete data

### Deliverables

- working Strava connection
- recent activity retrieval
- first structured activity review
- documented data limitations

---

## Week 3: Add Memory and Workflows

### Outcome

Participants create an assistant that remembers relevant context and can perform a repeatable weekly review.

### Topics

- long-term versus short-term memory
- structured versus unstructured storage
- storing athlete goals and constraints
- storing recent summaries and feedback
- designing the weekly review workflow
- separating data retrieval, reasoning, and output
- prompt testing
- identifying common failure modes

### Deliverables

- persistent athlete memory
- reusable weekly review workflow
- first full weekly summary
- test cases for good and bad outputs

---

## Week 4: Automate, Test, and Improve

### Outcome

Participants automate their workflow and make the assistant reliable enough for regular personal use.

### Topics

- scheduled jobs
- CRON or equivalent automation
- delivery channel setup
- logging and error handling
- model and infrastructure cost controls
- evaluating output quality
- handling uncertain or conflicting data
- creating a feedback loop
- planning future improvements

### Deliverables

- automated weekly review
- working delivery mechanism
- basic logging
- evaluation checklist
- improvement roadmap

---

## 8. Pre-Launch Work

Before selling the cohort, complete the following:

### Build the reference implementation

Create one end-to-end working version that:

- retrieves Strava activity data
- stores athlete context
- retains memory
- produces a useful weekly review
- runs automatically
- delivers the result reliably
- demonstrates clear limitations and boundaries

### Record a short demonstration

Create a two-minute demonstration showing:

1. Strava data being retrieved
2. athlete context being applied
3. the assistant generating a useful weekly review
4. the result being delivered automatically

### Test with a small number of people

Recruit 2–3 testers and observe:

- where setup becomes confusing
- which technical assumptions are too advanced
- which steps require templates
- where authentication fails
- what output they find genuinely useful
- how long the build actually takes

### Finalise the supported stack

Choose a primary stack and avoid presenting too many alternatives.

The course should have:

- one recommended LLM
- one recommended storage option
- one recommended automation approach
- one recommended delivery method
- documented alternatives only where necessary

---

## 9. Validation and Sales Plan

### Phase 1: Interest test

Publish a simple proposition:

> I’m building a practical four-week workshop for self-coached cyclists who want to create an AI training assistant that reads their Strava data, remembers their goals, and sends an automated weekly review.

Measure:

- direct messages
- comments
- email signups
- questions
- willingness to pay
- technical background
- most desired use cases

### Phase 2: Founding cohort invitation

Offer:

- founding price of $197
- limited cohort of 10–15 participants
- four live build sessions
- four office hours
- templates and reference implementation
- private support group
- recordings

### Phase 3: Direct outreach

Contact relevant warm prospects individually.

Prioritise:

- cyclists who engaged with previous AI and Strava content
- self-coached cyclists already experimenting with LLMs
- developers or technical professionals who cycle
- coaches who appear interested in building a personal version

The goal is not broad reach.

The goal is qualified interest from people likely to complete the build.

---

## 10. Sales Page Structure

The initial sales page only needs:

### Headline

**Build Your Own AI Training Assistant in 30 Days**

### Subheadline

Connect your Strava data to an AI assistant that understands your goals, remembers your training context, and automatically reviews your week.

### Problem

Most cyclists have plenty of training data but no system that:

- remembers their context
- explains what changed
- connects recent activity to longer-term goals
- delivers useful reflection without manual prompting

### Outcome

By the end of four weeks, participants will have a working personal assistant that can:

- read relevant Strava activity data
- remember athlete goals and constraints
- review recent training
- generate an automated weekly summary

### Format

- four-week live cohort
- weekly build session
- weekly office hour
- templates
- reference implementation
- recordings
- private group support

### Price

**Founding cohort: $197 one-time**

### Boundaries

Clearly state that this is:

- a technical build workshop
- not professional coaching
- not medical advice
- not a guarantee of training outcomes

---

## 11. Metrics to Track

### Acquisition

- landing page visits
- waitlist signups
- replies and direct messages
- checkout conversion
- source of each buyer

### Delivery

- live session attendance
- weekly task completion
- support requests
- technical blockers
- average time to complete each stage

### Outcome

- participants who connect Strava
- participants who create persistent memory
- participants who generate a weekly review
- participants who automate the workflow
- participants who complete the full build

### Commercial

- total revenue
- refund requests
- willingness to pay for advanced support
- interest from coaches or clubs
- demand for done-with-you implementation

---

## 12. Decision Gates

### Proceed with the founding cohort if

- at least 10 people indicate serious interest
- at least 5 are willing to pay before the full course is built
- the reference implementation works reliably
- the build can be completed by a reasonably technical cyclist

### Increase the price if

- completion is high
- participants report strong value
- support load is manageable
- testimonials demonstrate clear outcomes
- demand exceeds available cohort places

### Develop a professional version if

- several coaches join or enquire
- coaches identify clear time-saving workflows
- the assistant can support multiple athletes safely
- there is willingness to pay $500–$1,500 or more

### Stop or reposition if

- people find the concept interesting but will not pay
- the technical setup is too complex for the target audience
- completion is low
- the output is not substantially better than using a normal LLM manually
- support requirements make the economics unattractive

---

## 13. Risks and Mitigations

### Risk: The audience is too small

**Mitigation:** Start with cyclists, but design the underlying curriculum so it can later extend to runners, triathletes, coaches, and other quantified-self users.

### Risk: The technical build is too complex

**Mitigation:** Provide a reference implementation, templates, and one recommended stack. Remove optional complexity from the first version.

### Risk: Participants expect actual coaching

**Mitigation:** Position the product as an AI training assistant and technical build workshop. Use clear disclaimers and avoid promises about performance outcomes.

### Risk: The course competes with Streeka

**Mitigation:** Position the course as a DIY system for technically curious users. Position Streeka as the maintained, packaged, ready-to-use version.

### Risk: Support becomes unmanageable

**Mitigation:** Use cohort-based group support, standardise the stack, document common failures, and exclude bespoke integrations.

### Risk: Strava or MCP limitations block the build

**Mitigation:** Test the full reference flow before launch and maintain a fallback architecture.

---

## 14. Relationship to Streeka

The course and Streeka should occupy different positions.

### The course

- DIY
- educational
- technical
- customisable
- requires setup
- aimed at curious builders

### Streeka

- ready to use
- maintained
- mobile
- integrated
- reliable
- does not require technical setup

The course can strengthen Streeka by:

- demonstrating the complexity behind good AI coaching systems
- educating the market
- revealing desired features
- producing content and authority
- creating a pool of advanced users
- making the done-for-you product more attractive

---

## 15. Immediate Action Plan

### Step 1

Build the smallest working reference implementation.

### Step 2

Test it with 2–3 cyclists.

### Step 3

Record the two-minute demonstration.

### Step 4

Publish the interest test and collect a waitlist.

### Step 5

Offer a founding cohort at $197.

### Step 6

Only build the remaining course material once at least 5 people have paid.

### Step 7

Run the cohort, measure completion, and document every point of friction.

### Step 8

Use the results to decide whether to:

- run a second cohort
- raise the price
- create an evergreen course
- add a done-with-you tier
- create a professional coach version
- fold the strongest workflows into Streeka

---

## 16. First Milestone

The first milestone is not $1,000 per month.

It is:

> **Ten paid participants, six completed assistants, and three strong case studies.**

That would provide enough evidence to decide whether this is a real offer, a useful lead generator for Streeka, a higher-ticket implementation opportunity, or merely another AI idea that looked unusually handsome on a landing page.
