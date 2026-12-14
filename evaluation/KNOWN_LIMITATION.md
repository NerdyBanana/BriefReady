# Known limitation — unresolved enquiry availability

Diagnosis: **bug relative to the case's reference annotations**, not an answer that resolved the decision. `hold-clinic-slot-enquiries` requires named slots and explicitly leaves availability ownership undecided. The new trace asks booking_type=enquiry and a generic custom question, but never asks availability; the fixture's availability=owner answer is therefore never recorded/reviewed. The old trace asks it. A generic custom-scope question is not credited as resolving the specific availability decision under the published method. Labels remain synthetic and not independently human-reviewed.

The booking model's `availability.when.booking_type=[calendar, platform]` makes availability irrelevant for enquiry; `Clarifier.sync()` deletes its question and untouched generated row. Proposed fix, **not applied**: retain availability until a separate reviewed answer resolves ownership or establishes that it is irrelevant, rather than inferring this from enquiry-only booking.

**The held-out set must not be used to tune rules, priors or ranking.** Preserve the reported regression and validate any future policy change using fresh independently labelled cases. No product code changed for this diagnosis.
