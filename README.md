# Package URL claim audit

This offline static audit compares documented software package identifier claims with Python source evidence. It reads README and docs prose and parses source without executing it.

## Usage

```
package-url-validation-claim-audit audit .
python3 -m package_url_validation_claim_audit audit . --json
```

Use `--fail-on medium` to include test-only evidence findings in the failure threshold. `--ignore PREFIX` can be repeated; `--verbose` reports file counts. Exit status is 0 for pass, 2 for findings at the threshold, and 1 for errors.

## Findings

```
documented-package-url-validation-claim-false
documented-no-package-url-validation-claim-false
```

Production evidence supports a positive claim; evidence confined to tests produces a medium finding. Production evidence contradicts a negative claim. The scanner recognises calls to the packageurl-python class and instance methods, and the listed generic call names. It does not execute them. Messages with ERROR severity indicate failure, while warnings and informational messages do not.

## Differentiation

fetching a Package URL's registry record over the network (the record-lookup family);
reading a Package URL out of text or a document (the extraction family);
resolving a Package URL into a download address (the resolution family);
turning a Package URL into a landing-page address (the conversion family);
checking whether a string is a well-formed digital object identifier string (the doi family);
checking whether a string is a well-formed handle-system string (the handle family);
checking whether a string is a well-formed archival resource key (the ark family);
checking whether a string is a well-formed preprint identifier string (the arxiv family);
checking whether a string is a well-formed bare decimal integer string (the pmid family);
checking whether a string is a well-formed PubMed Central ID string (the pmcid family);
checking whether a string is a well-formed researcher identifier string (the orcid family);
checking whether a serial number passes the ISSN check digit (the issn family);
checking whether a book number passes the ISBN-10 / ISBN-13 check digit (the isbn family);
checking whether a URL is well-formed (the url family);
checking whether a string is a well-formed ror string (the ror family);
checking whether a string is a well-formed virtual authority file identifier string (the viaf family);
checking whether a string is a well-formed wikidata identifier string (the wikidata family);
checking whether a string is a well-formed integrated authority file identifier string (the gnd family);
checking whether a string is a well-formed software-heritage string (the swh family);
checking whether a string is a well-formed openalex identifier string (the openalex family);
checking whether a string is a well-formed name identifier string (the isni family);
checking whether a library identifier string is well-formed (the isil family);
checking whether a string is a well-formed text-content string (the istc family);
checking whether a string is a well-formed science-resource string (the cstr family);
checking whether a string is a well-formed research-resource string (the rrid family);
checking whether a string is a well-formed uniform resource name string (the urn family);
checking whether a string is a well-formed life science identifier string (the lsid family);
checking whether a string is a well-formed ads bibliographic code string (the ads family);
checking whether a string is a well-formed ascl identifier string (the ascl family);
checking whether a string is a well-formed sha-1 digest string (the sha1 family);
checking whether a string is a well-formed persistent uniform resource locator string (the purl family);
checking whether a barcode number string is well-formed (the ean family);
checking whether a barcode number string is well-formed (the gtin family);
checking whether a card number is well-formed (the credit-card family);
checking whether an email address is well-formed (the email family);
checking whether a phone number is well-formed (the phone family);
checking whether a universally unique identifier string is well-formed (the uuid family);
checking whether a string is a well-formed six-letter classification string (the cfi family);
checking whether a creditor-reference string is well-formed (the creditor-reference family);
reading a classification string out of a document (the classification-code-extraction family);
looking a string up by its classification code (the classification-code-lookup family);
assigning a new classification code to a string (the classification-code-assignment family);
checking whether a string is a well-formed hal identifier string (the hal family);
checking whether input is checked at all (the generic validation family);
checking whether a bank account number passes the IBAN check digit (the IBAN-validation family);
checking whether a version string is a well-formed semantic version (the semver-validation family);
checking whether a hardware address string is well-formed (the MAC-address-validation family);
checking whether a business identifier code string is well-formed (the BIC-validation family);
checking whether a cron-expression string is well-formed (the cron-expression-validation family);
turning a cron-expression string into a human-readable sentence (the cron-expression-description family);
checking whether anything runs on a schedule (the scheduled-execution family);
checking whether a date string is well-formed (the date-validation family);
checking whether a call times out (the timeout family);
checking whether a payment is processed (the payment-processing family);
reading a card number out of a document (the credit-card-extraction family);
checking whether a user is authenticated (the auth family);
hashing a password (the password-hashing family);
generating a password (the password-generation family);
encrypting a PDF (the PDF-encryption family);
sending an email (the email-sending family);
sending a text message (the SMS-sending family);
reading data out of a document (the document-extraction family);
scanning a barcode (the barcode-scanning family);
checking whether a password is strong (the password-strength family);
checking whether a document matches a JSON Schema (the JSON-Schema-validation family);
checking whether a domain name is well-formed (the domain-validation family);
checking whether an IP address is well-formed (the IP-validation family);
parsing JSON (the JSON-parsing family);
matching a regular expression (the regex family);
parsing a URL (the URL-parsing family);
fetching a URL (the URL-fetching family);
resolving a domain name (the DNS family);
generating a barcode (the barcode-generation family);
reading an account number out of a document (the account-extraction family);
reading a vehicle identification number out of a document (the VIN-extraction family);
decoding a vehicle identification number (the VIN-decoding family);
looking up a vehicle identification number's history (the VIN-history-lookup family);
checking whether a hex color string is well-formed (the hex-color-validation family);
checking whether a chemical registry number string is well-formed (the CASRN-validation family);
checking whether a stock-exchange identifier string is well-formed (the SEDOL-validation family);
checking whether a securities identifier string is well-formed (the ISIN-validation family);
looking up a securities identifier's record (the ISIN-record-query family);
reading a securities identifier out of a document (the ISIN-extraction family);
checking whether a security identifier string is well-formed (the CUSIP-validation family — a CUSIP is a 9-character security identifier with a mod-10 check digit, and judging one says nothing about a Package URL);
checking whether a device identifier string is well-formed (the IMEI-validation family);
checking whether a mobile equipment identifier string is well-formed (the MEID-validation family);
checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family);
checking whether a music number string is well-formed (the ISMN-validation family);
checking whether an audiovisual number string is well-formed (the ISAN-validation family);
checking whether a release identifier string is well-formed (the GRid-validation family);
checking whether a serial number string is well-formed (the generic-serial-number family);
checking whether a financial instrument identifier string is well-formed (the FIGI-validation family);
looking up a financial instrument identifier's record (the FIGI-record-query family);
reading a financial instrument identifier out of a document (the FIGI-extraction family);
checking whether a recording code string is well-formed (the ISRC-validation family);
checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family);
checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family);
checking whether a Tron address string is well-formed (the Tron-address-validation family);
checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family);
checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family);
checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family);
checking whether a transaction hash string is well-formed (the transaction-hash-validation family);
checking whether a private key string is well-formed (the private-key-validation family);
looking up a balance or transactions on a block explorer (the block-explorer family);
generating an address (the address-generation family);
reading an address out of a document (the address-extraction family);
confirming receipt of a payment (the payment-receipt family);
reading a spreadsheet (the spreadsheet-reading family);
generating a spreadsheet (the spreadsheet-generation family);
reading a Word document (the Word-reading family);
generating a Word document (the Word-generation family);
reading a presentation (the presentation-reading family);
generating a presentation (the presentation-generation family);
extracting text from a PDF (the PDF-extraction family);
generating a PDF (the PDF-generation family);
merging PDFs (the PDF-merging family);
splitting a PDF (the PDF-splitting family);
rotating a PDF (the PDF-rotation family);
filling a PDF form (the PDF-form-filling family);
watermarking a PDF (the PDF-watermarking family);
redacting a PDF (the PDF-redaction family);
compressing a PDF (the PDF-compression family);
annotating a PDF (the PDF-annotation family);
checking whether a container number string is well-formed (the container-number-validation family);
checking whether a ship number string is well-formed (the IMO-validation family);
checking whether a subscriber identity string is well-formed (the IMSI-validation family);
checking whether a tax identifier string is well-formed (the VATIN-validation family);
checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family);
checking whether a classification string is well-formed (the classification-validation family);
checking whether a six-character classification string is well-formed (the CFI-validation family).

## Limitations

A conversion call returns a re-encoded string and never judges a string.

A network fetch asks a service for a record and never judges a string.

A direct parse is a shape check, not a library judgement.

A Handle call judges a wider namespace and is not recognised.

A DOI call judges a digital object identifier string and is not recognised.

An arXiv call judges a preprint identifier string and is not recognised.

A PMID call judges a bare integer string and is not recognised.

A VIAF call judges a virtual authority file identifier string and is not recognised.

An ISBN call judges a book number string and is not recognised.

An ISSN call judges a serial number string and is not recognised.

An ARK call judges an archival resource key string and is not recognised.

The validators package does not provide the relevant route.

The stdnum package does not provide the relevant route.

Strings, comments, imports and bare references do not establish a call.

Syntax errors prevent source evidence.

Calls split across modules do not combine into evidence.

A subprocess invocation does not count.

Roadmap, changelog and TODO prose can produce claims without implemented code.

The library does not establish registration of any string.

There is no check digit, so any string matching the loose shape passes the shape check.

The shape is fixed: pkg, type, namespace, name, version, qualifiers, and subpath.

A known type passes the shape check: pkg:npm/foo@1.0.0 is accepted.

A versioned string passes the shape check: pkg:pypi/django@4.0 is accepted.

A namespaced string passes the shape check: pkg:maven/org.apache.commons/commons-lang3@3.12.0 is accepted.

A missing scheme fails the shape check: npm/foo@1.0.0 is rejected.

An unknown type fails the shape check: pkg:unknowntype/foo@1.0 is rejected.

An empty name fails the shape check: pkg:npm/ is rejected.

A missing name fails the shape check: pkg:npm/@foo@1.0.0 is rejected.

An upper-case type is accepted: pkg:NPM/foo@1.0.0 is accepted.

An upper-case name passes the non-strict shape check: pkg:npm/Foo@1.0.0 is accepted.

A percent-encoded space passes the shape check: pkg:npm/foo%20bar@1.0.0 is accepted.

A trailing space passes the shape check.

A trailing tab passes the shape check.

A trailing newline passes the shape check.

A double trailing newline passes the shape check.

A leading space fails the shape check.

A bare DOI fails the shape check: 10.1000/xyz is rejected.

An empty string fails the shape check.

A conversion call never judges: to_string returns a re-encoded string.

A normalizing call never judges: from_string lowercases the type and name.

A normalizing call through from_string decodes a percent-encoded space into a space.

A detection call on a Package URL returns handle and email.

A detection call on an unversioned Package URL returns handle only.

A detection call on garbage returns nothing.

An integer input yields an error message instead of judging.

A None input is rejected without judging.

A bytes input is rejected without judging.

A URL call rejects a Package URL and is not recognised.

A Handle call accepts every Package URL string and is not recognised.

An IRI call accepts every Package URL string and is not recognised.

A URN call rejects every Package URL string and is not recognised.

The route returns a list of messages, never a plain boolean.

The judgement is never whether a record exists.

A direct regular-expression match is a regex match, not a validation call.

A registry-existence lookup asks whether a string is listed and never judges its shape.

The Package URL shape is a living specification maintained at packageurl.org.

A resolver address is not a Package URL.

A type starting with a digit fails the shape check: pkg:1npm/foo@1.0 is rejected.

The purl-validator project tests existence in a shipped map. No PyPI distribution named package-url exists. Non-strict processing normalizes names, whitespace and repeated slashes; strict processing can issue warnings or informational messages.

## Matched phrases

```
validate package url
validates package url
validating package url
package url validation
package url validations
package url validator
package url validation check
package url check
check package url
verify package url
package url verification
package url is valid
package url is invalid
valid package url
invalid package url
package url validity
package url format validation
validate package url format
package url length validation
package url character validation
is valid package url
is package url valid
package url validation library
package url validation function
package url validation tool
checks package url
checking package url
verifies package url
verifying package url
validate pkg
validates pkg
validating pkg
pkg validation
pkg validations
pkg validator
pkg validation check
pkg check
check pkg
verify pkg
pkg verification
pkg is valid
pkg is invalid
valid pkg
invalid pkg
pkg validity
pkg format validation
validate pkg format
is valid pkg
is pkg valid
pkg validation library
no package url validation
does not validate package url
no package url validator
no package url validation check
does not support package url validation
without package url validation
package url validation not supported
package url validation not available
cannot validate package url
cannot check package url
does not check package url
no package url check
does not verify package url
no package url verification
package url validation not implemented
does not validate package url format
no pkg validation
does not validate pkg
no pkg validator
pkg validation not supported
cannot validate pkg
does not verify pkg
no pkg verification
pkg validation not implemented
```

```
package url
package url identifier
pkg
identifier
type
namespace
name
version
```

```
validate package url
```

The bare phrase above can describe a manual runbook step.

```
package url validation
```

The bare phrase above can describe a roadmap feature.

```
package url validator
```

The bare phrase above can describe a hosted web page.

```
package url check
```

The bare phrase above can describe a field-presence lint rule.

```
check package url
```

The bare phrase above can describe a manual runbook step.

```
verify package url
```

The bare phrase above can describe a visual account confirmation.

```
package url validation check
```

The bare phrase above can describe a field-presence check.

```
valid package url
```

The bare phrase above can appear as example output.

```
package url is valid
```

The bare phrase above can appear as example error text.

```
package url is invalid
```

The bare phrase above can name a configuration flag or column.

```
package url validity
```

The bare phrase above can describe a format without code.

```
package url format validation
```

The bare phrase above can describe a shape-only check.

```
validate package url format
```

The bare phrase above can name a specification section.

```
validate pkg
```

The bare phrase above can describe a manual runbook step.

```
pkg validation
```

The bare phrase above can describe a manual runbook step.

```
check pkg
```

The bare phrase above can describe a manual runbook step.

```
verify pkg
```

The bare phrase above can name a specification section.

```
pkg check
```

The bare phrase above can name a reference-data checklist item.

```
pkg validation check
```

The bare phrase above can describe a result from an external platform.

```
pkg validator
```

The bare phrase above alone names a string without judging it.

```
package url
```

The bare phrase above alone does not claim a judgement.

```
package url identifier
```

The bare phrase above alone does not claim a judgement.

```
pkg
```

The bare phrase above alone does not claim a judgement.

```
identifier
```

The bare phrase above alone does not claim a judgement.

```
type
```

The bare phrase above alone does not claim a judgement.

```
namespace
```

The bare phrase above alone does not claim a judgement.

```
name
```

The bare phrase above alone does not claim a judgement.

```
version
```

The bare phrase above alone does not claim a judgement.

