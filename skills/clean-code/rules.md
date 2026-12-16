# Clean code rule catalogue

Applies to every programming language, production code and test code. Apply every section. Each rule names its source: **CC** *Clean Code* (heuristic IDs C, E, F, G, J, N, T from chapter 17), **RF** *Refactoring* 2nd ed. (smell → refactorings), **PSD** *A Philosophy of Software Design* (red flags), **PP** *The Pragmatic Programmer* 20th ed., **CCo** *Code Complete* 2nd ed.

The goal behind every rule: manage complexity (CCo), keep code easy to change (PP *ETC*), and invest in design continually rather than patching tactically (PSD *strategic programming*). Leave no broken windows: fix a bad design or name when you see it (PP), and leave code cleaner than you found it (CC *Boy Scout Rule*).

## 1. Names

- Intention-revealing: a name says why the thing exists, what it does and how it is used. If it needs a comment, rename it. (CC, N1)
- Avoid disinformation: no `list` for something that is not a list, no names that differ in tiny ways, no `l`/`O` as names. (CC)
- Make meaningful distinctions: no number series (`a1`, `a2`) or noise words (`Data`, `Info`, `Object`, `Manager`, `Processor`, `Helper`, `Util`, `the`, `a`). (CC)
- Pronounceable and searchable; name length grows with scope: long names for long scopes, short ones only for tiny loops. (CC N5, CCo)
- No encodings: no type or scope prefixes (`str_name`, `m_count`, `IOrder`). (CC N6)
- No mental mapping: a reader never translates a name into the concept it stands for. (CC)
- Types are nouns; functions are verbs or verb phrases; booleans read as predicates (`is_cancelled`, `has_coupon`). (CC, CCo)
- No cute names, puns or slang. (CC)
- One word per concept across the codebase (`fetch` or `get`, not both), and never one word for two concepts. (CC, PSD *consistency*)
- Use solution-domain names (patterns, algorithms) for technical concepts and problem-domain names (the business's own vocabulary) for everything else. (CC, CC N3)
- Names at the right level of abstraction: say what it means, not how it is implemented (`phone_line`, not `dial_up_modem`). (CC N2)
- Unambiguous and precise: `customer_totals_by_email`, not `result`. A vague name, or one that is hard to pick, is a red flag that the design is unclear. (CC N4, PSD *Vague Name*, *Hard to Pick Name*)
- Add meaningful context (`address_state`, or an `Address` type), never gratuitous context (a project prefix on every type). (CC)
- Names describe side effects: `create_or_return_cached_session`, not `get_session`. (CC N7)
- Rename when the name stops fitting. (PP *Name Well; Rename When Needed*)

## 2. Functions and routines

- Small, and do one thing: you cannot extract another function whose name is not a restatement. (CC, G30)
- Functional cohesion: everything in a routine serves its one purpose. (CCo)
- Deep, not shallow: the interface is much simpler than the implementation. Pass-through methods that only forward a call are removed. (PSD *Shallow Module*, *Pass-Through Method*)
- One level of abstraction per function, descending exactly one level into each helper (stepdown rule). (CC G6, G34)
- Few arguments: zero to two ideal, three needs justification, more → a parameter object. Use every parameter; never use one as a working variable. Order parameters consistently (inputs, then modified, then outputs). (CC F1, RF *Introduce Parameter Object*, *Preserve Whole Object*, CCo)
- No flag or selector arguments: split into separate functions. (CC F3, G15, RF *Remove Flag Argument*)
- No output arguments; return values. (CC F2)
- No hidden side effects; the name states everything the function does. (CC, N7)
- Command–query separation. (CC, RF *Separate Query from Modifier*)
- Name every step: each intermediate result and each compound condition is an explaining variable named for its domain meaning; an `if` tests a name. (CC G19, G28, RF *Extract Variable*, *Decompose Conditional*, *Consolidate Conditional Expression*)
- Avoid negative conditionals. (CC G29)
- No obscured intent: dense one-line expressions, run-on chains and unexplained numbers are expanded into named steps. (CC G16)
- Guard clauses instead of deep nesting; nesting beyond three levels is a defect. (RF *Replace Nested Conditional with Guard Clauses*, CCo)
- Keep decision points low (about ten per routine at most); a routine with more is split. (CCo)
- Replace a type or status switch that appears more than once with polymorphism or a lookup table; bury a necessary switch in one factory. (CC, G23, RF *Replace Conditional with Polymorphism*, CCo *table-driven methods*)
- Prefer the language's error mechanism to error codes, and keep error handling separate from the work it guards: error handling is one thing. (CC)
- Function names say what they do. (CC G20)
- Understand the algorithm before calling it done; code that works by coincidence is not finished. (CC G21, PP *Don't Program by Coincidence*)
- Make logical dependencies physical: a function that depends on another's assumption asks it explicitly instead of assuming. (CC G22)
- No hidden temporal coupling: when calls must happen in order, make each step return what the next one needs. (CC G31)
- Dead functions are deleted. (CC F4)
- Don't hoard state; pass it from function to function (transforming programming). (PP)

## 3. Comments

- Code explains *what*; comments explain *why*: intent, clarification of an obscure but unchangeable API, units, invariants, warnings of consequences, amplification of something easy to miss. (CC, PSD)
- Write interface comments for every public module, type and function: what a caller needs, never how it is implemented. (PSD *Implementation Documentation Contaminates Interface*; CC endorses such comments for public APIs)
- Write the interface comment first; if a function is hard to describe, its design is wrong. (PSD *comments first*, *Hard to Describe*)
- Delete: inappropriate information (change history, authors), obsolete comments, redundant comments that repeat the code, mumbling, misleading comments, mandated boilerplate that says nothing a caller needs, journal entries, noise, position markers, closing-brace comments, attributions, commented-out code, markup in source comments, non-local information, too much information. (CC C1–C5, PSD *Comment Repeats Code*)
- A comment written well: brief, precise, correct grammar. (CC C4)
- A comment compensating for a bad name or a long expression means rename or extract instead. (CC, RF *Extract Function*, *Introduce Assertion*)
- A TODO states the reason, and is never a substitute for doing the work now. (CC)
- Code a reader cannot understand quickly is a defect to fix in the code, not with a comment. (PSD *Nonobvious Code*)

## 4. Formatting and layout

- Layout shows logical structure; follow the project's formatter and the team's rules, never fight them. (CC, CCo)
- Newspaper metaphor: high-level concepts at the top, detail below. (CC)
- Vertical openness: a blank line between concepts. Vertical density: related lines together. (CC)
- Vertical distance: variables declared close to first use; instance variables in one well-known place; a caller above its callee; conceptually related code together. (CC, G10, CCo)
- Keep lines short; horizontal spacing shows precedence and association. (CC)
- One language per source file where possible: no large blocks of SQL, HTML or shell embedded in another language's file. (CC G1)
- Clutter (empty constructors, unused variables, meaningless comments) is removed. (CC G12)
- Be consistent: do similar things the same way everywhere. (CC G11, PSD)
- Don't be arbitrary: structure follows a reason a reader can see. (CC G32)

## 5. Variables and data types

- Initialize each variable where it is declared, close to its first use; minimize its scope, span and live time. (CCo, PP *Act Locally*)
- One purpose per variable; no hidden meanings (a count that is −1 for "error"). (CCo)
- Named constants for magic numbers and strings; one constant per meaning. (CC G25, CCo)
- Use enumerated types instead of constant groups; never inherit constants to get access to them. (CC J2, J3, CCo)
- Be precise: exact decimal types or integer minor units for money, never compare floating point for equality, check for division by zero, handle overflow and empty collections. (CC G26, CCo)
- Encapsulate boundary conditions: compute `next_level = level + 1` once, not `level + 1` in five places. (CC G33)
- Keep configurable data at high levels: defaults and constants that a caller may change sit at the top, not buried in a low-level function. (CC G35)
- Prefer immutability; mutable shared state needs a reason. (CCo, PP, RF *Mutable Data*)

## 6. Control structures

- Straight-line code: order statements so dependencies are obvious, and group related statements. (CCo, RF *Slide Statements*)
- Conditionals: handle errors first (guard clauses), then the normal path; avoid empty branches. (CCo)
- Simplify boolean expressions: positive form, De Morgan where it reads better, explicit grouping. (CCo)
- Loops: one job per loop; clear entry and exit; never change the loop variable inside the body; keep loops short enough to see whole. (CCo, RF *Split Loop*)
- Replace a loop with a pipeline when the pipeline reads more clearly, and the other way round. (RF *Replace Loop with Pipeline*)
- Recursion only with a clear base case and bounded depth; no goto. (CCo)
- Prefer structure over convention: enforce a design decision with types or interfaces, not with naming agreements. (CC G27)

## 7. Objects and data structures

- Objects hide data and expose behaviour; data structures expose data and have no behaviour. Do not build hybrids. (CC, RF *Data Class*)
- Law of Demeter: talk only to immediate collaborators; no train wrecks or transitive navigation. (CC G36, PP *Don't Chain Method Calls*, RF *Message Chains* → *Hide Delegate*)
- Tell, don't ask: move behaviour to the object that has the data. (PP, CC G14, RF *Feature Envy* → *Move Function*)
- Replace primitive obsession with small value types (money, email, country code). (RF *Primitive Obsession* → *Replace Primitive with Object*)
- Replace ad-hoc maps and tuples with typed records. (RF *Data Clumps* → *Introduce Parameter Object*, *Extract Class*)
- Avoid global data; encapsulate it behind a function when it must exist. (PP, RF *Global Data* → *Encapsulate Variable*)
- Base types never depend on their derived types. (CC G7)
- Don't expose more than needed: small interfaces, few public members. (CC G8, PSD *Overexposure*)
- Avoid artificial coupling: things that do not depend on each other are not put together. (CC G13)
- Put code where a reader expects it. (CC G17)
- Prefer non-static methods when the behaviour might vary by type. (CC G18)
- Prefer composition and interfaces to inheritance; a subtype honours its base type's contract (Liskov). (PP *Inheritance Tax*, CCo, RF *Replace Subclass with Delegate*)

## 8. Classes and modules

- Organize a class: constants, then fields, then public methods, each followed by the private helpers it uses. (CC)
- Small, measured by responsibilities: one reason to change (SRP). (CC)
- High cohesion: methods use most of the class's fields; low cohesion → split. (CC)
- Open for extension, closed for modification: add behaviour by adding code, not by editing a switch. (CC)
- Depend on abstractions at boundaries (dependency inversion); inject collaborators instead of reaching for globals. (CC)
- Interface segregation: no client depends on methods it does not use; split a fat interface into role interfaces shaped by what each client needs. (R. C. Martin, SOLID; PSD *Overexposure*)
- Deep modules: small interface, substantial hidden functionality. (PSD)
- Information hiding: a design decision lives in one module and does not leak into others' interfaces. (PSD *Information Leakage*)
- Decompose by knowledge, not by the order things happen: no "read", "parse", "save" modules that all know the same file format. (PSD *Temporal Decomposition*)
- Make modules somewhat general-purpose; separate general-purpose code from special-purpose code. (PSD *Special-General Mixture*)
- Different layer, different abstraction; adjacent layers with the same abstraction are merged. (PSD)
- Pull complexity downward: a module absorbs difficulty instead of pushing it onto callers through parameters or configuration. (PSD)
- Two methods that cannot be understood without each other are merged or redesigned. (PSD *Conjoined Methods*)
- Repeated code fragments mean a missing abstraction. (PSD *Repetition*)
- Design it twice: consider at least two designs for an important interface before choosing. (PSD)
- Orthogonality: changing one thing does not require changing unrelated things. (PP)

## 9. Systems

- Separate construction from use: object graphs are built at the entry point, in factories or through dependency injection; business logic never builds its own collaborators. (CC ch. 11)
- Cross-cutting concerns (logging, transactions, security, caching) are applied in one place (decorators, middleware, proxies), not scattered through business logic. (CC ch. 11)
- Use standards where they add demonstrable value, not by default. (CC ch. 11)
- Configuration that changes between environments lives outside the code. (PP *Parameterize Your App Using External Configuration*)
- No credentials, keys, tokens or environment-specific endpoints in source code; they come from configuration or a secret store at the entry point. (PP *Stay Safe Out There*)

## 10. Error handling and defensive programming

- Use the language's standard error mechanism (exceptions, error values, result types), never error codes or null sentinels a caller can silently ignore. (CC)
- Write the error-handling path first, then the code inside it. (CC)
- Define error types in terms of what the caller needs to do. (CC)
- Error messages give context: what failed and with which input. (CC)
- Handle the narrowest error you can; never swallow one with a catch-all. (CC, PP *Dead Programs Tell No Lies*)
- Don't return null and don't pass null; return an empty collection or a special-case object. (CC, RF *Introduce Special Case*)
- Define errors out of existence where reasonable: design APIs whose normal behaviour covers the edge case. Mask errors at a low level or aggregate them at a high one. (PSD)
- Wrap third-party errors at the boundary in your domain's terms. (CC)
- Validate input at the system boundary (barricade); inside it, assert impossible states. (CCo, PP *Design by Contract*, *Use Assertions to Prevent the Impossible*)
- Crash early rather than continue with corrupt state. (PP)
- Every resource acquired is released by the same unit, on every path. (PP *Finish What You Start*)
- Never override safeties: do not disable warnings, failing tests or checks to make a build pass. (CC G4)
- Implement the obvious behaviour a reader expects from the name, and handle every boundary case correctly. (CC G2, G3)

## 11. Boundaries

- Keep third-party APIs behind a thin adapter in your own terms. (CC ch. 8)
- Learn a third-party API with learning tests that pin the behaviour you rely on. (CC ch. 8)
- For code that does not exist yet, define the interface you wish you had and adapt to the real one later. (CC ch. 8)

## 12. Concurrency

- Concurrency code is its own responsibility, kept apart from other code. (CC ch. 13)
- Limit the scope of shared data; prefer copies and thread-confined data; make threads as independent as possible. (CC ch. 13, PP *Shared State Is Incorrect State*)
- Know the thread-safe primitives and collections of the platform, and the classic execution models (producer–consumer, readers–writers, dining philosophers). (CC ch. 13)
- Avoid dependencies between synchronized methods on a shared object; keep critical sections small. (CC ch. 13)
- A resource that is not thread-safe (a connection, a session, a file handle) belongs to one thread; give each worker its own, or serialize access. (CC ch. 13)
- Divide work between threads; never give every thread the same work. (CC ch. 13)
- Design for clean shutdown from the start. (CC ch. 13)
- Treat a one-off failure as a possible threading bug; test threaded code with more threads than processors, on several platforms, and with instrumentation that varies ordering. (CC ch. 13, PP *Random Failures Are Often Concurrency Issues*)

## 13. Duplication and simplicity

- DRY: every piece of knowledge has one authoritative representation, including constants, rules and formats. (PP, CC G5)
- Copy-paste with small edits → extract the shared part. (RF *Duplicated Code* → *Extract Function*, *Slide Statements*, *Pull Up Method*)
- KISS: choose the simplest design that solves the problem; cleverness that costs a reader time is complexity, not elegance. (PSD *complexity*, CC ch. 12)
- YAGNI: no speculative generality, unused parameters, hooks "for later", or an abstraction with one implementation and no test seam need. (RF *Speculative Generality*)
- Remove dead code, unused imports and unused variables. (CC G9, RF)
- Four rules of simple design, in priority order: runs all the tests, contains no duplication, expresses the intent of the programmer, minimizes the number of types and methods. (CC ch. 12)
- Know the algorithmic cost of what you write; estimate before you optimize. (PP)
- Refactor early, refactor often. (PP)

## 14. Tests

- Three laws of test-driven development: no production code without a failing test; no more test than enough to fail; no more production code than enough to pass. (CC ch. 9)
- Keep tests as clean as production code; readability is the most important property of a test. (CC ch. 9)
- Domain-specific testing language: helpers and builders that make tests read like a specification. (CC ch. 9)
- Tests may trade efficiency for clarity (dual standard), never clarity for brevity. (CC ch. 9)
- One concept per test; build–operate–check (given–when–then) structure. (CC ch. 9)
- Expected values are named literals worked out by hand, never recomputed with the production formula: a test that repeats the formula passes when the formula is wrong.
- F.I.R.S.T.: fast, independent, repeatable, self-validating, timely. (CC ch. 9, T9)
- Test everything that could break; a test suite is insufficient while any condition or calculation is unverified. (CC T1)
- Measure coverage when the project can, and read the gaps. (CC T2, T8)
- Don't skip trivial tests: their documentation value exceeds their cost. (CC T3)
- An ignored or skipped test is a question about an ambiguity; record the question. (CC T4)
- Test boundary conditions: at, just below and just above every limit. (CC T5)
- Exhaustively test near bugs: bugs congregate. (CC T6)
- Patterns of failure are revealing: order test cases so that which ones fail diagnoses the problem. (CC T7)
- Building and testing each take one step. (CC E1, E2)
- Test your software, or your users will. (PP)

## 15. Smell index

Use these names in review findings.

**Refactoring smells → fixes (RF ch. 3):** Mysterious Name → *Rename*; Duplicated Code → *Extract Function*, *Slide Statements*, *Pull Up Method*; Long Function → *Extract Function*, *Replace Temp with Query*, *Decompose Conditional*, *Split Loop*, *Replace Function with Command*; Long Parameter List → *Replace Parameter with Query*, *Preserve Whole Object*, *Introduce Parameter Object*, *Remove Flag Argument*, *Combine Functions into Class*; Global Data → *Encapsulate Variable*; Mutable Data → *Encapsulate Variable*, *Split Variable*, *Separate Query from Modifier*, *Remove Setting Method*, *Replace Derived Variable with Query*, *Change Reference to Value*; Divergent Change → *Split Phase*, *Move Function*, *Extract Class*; Shotgun Surgery → *Move Function*, *Move Field*, *Combine Functions into Class*, *Inline Class*; Feature Envy → *Move Function*, *Extract Function*; Data Clumps → *Extract Class*, *Introduce Parameter Object*, *Preserve Whole Object*; Primitive Obsession → *Replace Primitive with Object*, *Replace Type Code with Subclasses*, *Replace Conditional with Polymorphism*; Repeated Switches → *Replace Conditional with Polymorphism*; Loops → *Replace Loop with Pipeline*; Lazy Element → *Inline Function*, *Inline Class*, *Collapse Hierarchy*; Speculative Generality → *Collapse Hierarchy*, *Inline Function*, *Change Function Declaration*, *Remove Dead Code*; Temporary Field → *Extract Class*, *Introduce Special Case*; Message Chains → *Hide Delegate*, *Extract Function*, *Move Function*; Middle Man → *Remove Middle Man*, *Inline Function*, *Replace Superclass with Delegate*; Insider Trading → *Move Function*, *Move Field*, *Hide Delegate*; Large Class → *Extract Class*, *Extract Superclass*, *Replace Type Code with Subclasses*; Alternative Classes with Different Interfaces → *Change Function Declaration*, *Move Function*, *Extract Superclass*; Data Class → *Encapsulate Record*, *Remove Setting Method*, *Move Function*, *Split Phase*; Refused Bequest → *Push Down Method*, *Push Down Field*, *Replace Subclass with Delegate*; Comments → *Extract Function*, *Change Function Declaration*, *Introduce Assertion*.

**PSD red flags:** Shallow Module · Information Leakage · Temporal Decomposition · Overexposure · Pass-Through Method · Repetition · Special-General Mixture · Conjoined Methods · Comment Repeats Code · Implementation Documentation Contaminates Interface · Vague Name · Hard to Pick Name · Hard to Describe · Nonobvious Code.

**CC heuristics (ch. 17):** C1 Inappropriate Information · C2 Obsolete Comment · C3 Redundant Comment · C4 Poorly Written Comment · C5 Commented-Out Code · E1 Build Requires More Than One Step · E2 Tests Require More Than One Step · F1 Too Many Arguments · F2 Output Arguments · F3 Flag Arguments · F4 Dead Function · G1 Multiple Languages in One Source File · G2 Obvious Behavior Is Unimplemented · G3 Incorrect Behavior at the Boundaries · G4 Overridden Safeties · G5 Duplication · G6 Code at Wrong Level of Abstraction · G7 Base Classes Depending on Their Derivatives · G8 Too Much Information · G9 Dead Code · G10 Vertical Separation · G11 Inconsistency · G12 Clutter · G13 Artificial Coupling · G14 Feature Envy · G15 Selector Arguments · G16 Obscured Intent · G17 Misplaced Responsibility · G18 Inappropriate Static · G19 Use Explanatory Variables · G20 Function Names Should Say What They Do · G21 Understand the Algorithm · G22 Make Logical Dependencies Physical · G23 Prefer Polymorphism to If/Else or Switch/Case · G24 Follow Standard Conventions · G25 Replace Magic Numbers with Named Constants · G26 Be Precise · G27 Structure over Convention · G28 Encapsulate Conditionals · G29 Avoid Negative Conditionals · G30 Functions Should Do One Thing · G31 Hidden Temporal Couplings · G32 Don't Be Arbitrary · G33 Encapsulate Boundary Conditions · G34 Functions Should Descend Only One Level of Abstraction · G35 Keep Configurable Data at High Levels · G36 Avoid Transitive Navigation · J1 Avoid Long Import Lists (language-specific: follow the language's import convention) · J2 Don't Inherit Constants · J3 Constants versus Enums · N1 Choose Descriptive Names · N2 Choose Names at the Appropriate Level of Abstraction · N3 Use Standard Nomenclature Where Possible · N4 Unambiguous Names · N5 Use Long Names for Long Scopes · N6 Avoid Encodings · N7 Names Should Describe Side-Effects · T1 Insufficient Tests · T2 Use a Coverage Tool · T3 Don't Skip Trivial Tests · T4 An Ignored Test Is a Question about an Ambiguity · T5 Test Boundary Conditions · T6 Exhaustively Test Near Bugs · T7 Patterns of Failure Are Revealing · T8 Test Coverage Patterns Can Be Revealing · T9 Tests Should Be Fast.
