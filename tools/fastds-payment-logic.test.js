// Run: node tools/fastds-payment-logic.test.js
const { fastdsPayment } = require("./fastds-payment-logic.js");
const assert = require("assert");
let n = 0;
const eq = (a, b, m) => { assert.deepStrictEqual(a, b, m); n++; };

// Declared 20 Nov 2026, Form 2 received 10 Dec 2026
let r = fastdsPayment({ declarationDate: "2026-11-20", issueDate: "2026-12-09", orderDate: "2026-12-10", amount: 100000 });
eq(r.orderBy, "2026-12-31", "order expected by end of the following month");
eq(r.dueDate, "2027-02-28", "pay within two months from end of December");
eq(r.extendedDate, "2027-04-30", "further two months");
eq(r.status, undefined);

// Paid on time
r = fastdsPayment({ issueDate: "2026-12-09", orderDate: "2026-12-10", paymentDate: "2027-02-28", amount: 100000 });
eq([r.status, r.interest, r.total], ["on time", 0, 100000]);

// One day late = one month interest
r = fastdsPayment({ issueDate: "2026-12-09", orderDate: "2026-12-10", paymentDate: "2027-03-01", amount: 100000 });
eq([r.status, r.months, r.interest, r.total], ["late, within the extended period", 1, 1000, 101000]);

// Paid in April = two months
r = fastdsPayment({ issueDate: "2026-12-09", orderDate: "2026-12-10", paymentDate: "2027-04-30", amount: 4800000 });
eq([r.months, r.interest, r.total], [2, 96000, 4896000]);

// After the extended period
r = fastdsPayment({ issueDate: "2026-12-09", orderDate: "2026-12-10", paymentDate: "2027-05-01", amount: 100000 });
eq(r.status, "after the extended period");

eq(r.total, undefined, "no amount outside the window");
r = fastdsPayment({declarationDate:"2026-12-31"});
eq([r.orderBy,r.status,r.dueDate],["2027-01-31","awaiting dates",undefined]);
r = fastdsPayment({issueDate:"2026-12-31",orderDate:"2027-01-01",paymentDate:"2027-03-12",amount:100000});
eq([r.status,r.dueDate,r.extendedDate,r.total],["different months",undefined,undefined,undefined]);
const january={issueDate:"2027-01-10",orderDate:"2027-01-12"};
r=fastdsPayment(january);
eq([r.dueDate,r.extendedDate,r.total],["2027-03-31","2027-05-31",undefined]);
eq(fastdsPayment({...january,paymentDate:"2027-01-11",amount:500}).ok,false);
eq(fastdsPayment({...january,orderDate:"2027-01-08"}).ok,false);
eq(fastdsPayment({...january,amount:"Infinity"}).ok,false);
eq(fastdsPayment({...january,amount:"1.1"}).ok,false);
eq(fastdsPayment({orderDate:"2026-12-02"}).dueDate,undefined);
eq(fastdsPayment({issueDate:"2026-12-02"}).dueDate,undefined);
eq(fastdsPayment({issueDate:"2026-08-01",orderDate:"2026-08-10"}).ok,false);
eq(fastdsPayment({orderDate:"2026-13-01"}).ok,false);
eq(fastdsPayment({...january,paymentDate:"2027-04-01",amount:100000}).interest,1000);

// Leap-year style month-end handling (order in Nov -> due 31 Jan)
r = fastdsPayment({ issueDate: "2026-11-30", orderDate: "2026-11-30", amount: 100000 });
eq(r.dueDate, "2027-01-31");

// Validation
eq(fastdsPayment({ amount: 100 }).ok, false, "needs a date");
eq(fastdsPayment({ issueDate: "2026-12-09", orderDate: "2026-12-10", amount: 0 }).ok, false, "needs amount");
eq(fastdsPayment({ declarationDate: "2027-01-05", amount: 100 }).ok, false, "after window");
eq(fastdsPayment({ declarationDate: "2026-08-01", amount: 100 }).ok, false, "before window");
eq(fastdsPayment({ declarationDate: "2026-12-10", orderDate: "2026-12-01", amount: 100 }).ok, false, "order before declaration");
eq(fastdsPayment({ orderDate: "2026-02-30", amount: 100 }).ok, false, "invalid date");
console.log("all " + n + " FAST-DS payment tests pass");
