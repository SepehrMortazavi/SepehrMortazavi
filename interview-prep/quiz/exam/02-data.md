# Data, Information & Models

Data vs information, DIKW, information model vs data model, serialization.

14 questions. Choose an answer, then open "Show answer".

---

### 1. How does ISO/IEC 2382 define 'data'?

- **A.** Knowledge that has been validated by experts and can therefore be used directly as a basis for business decisions
- **B.** Facts that have been processed and placed in context so that they answer who, what, where and when for a human reader of a report
- **C.** A reinterpretable representation of information in a formalized manner suitable for communication, interpretation, or processing
- **D.** Any collection of records that is stored in a database management system and can be queried with a formal language

<details>
<summary>Show answer</summary>

**C.** A reinterpretable representation of information in a formalized manner suitable for communication, interpretation, or processing

That is the standard vocabulary definition. 'Processed facts with context' describes information, not data.

<sub>Section: Data, Information &amp; Models · id d1 · Booklet section: 1.1</sub>

</details>

### 2. '42' alone vs. '42 front brake discs ready to ship in warehouse A at 08:00'. Which is correct?

- **A.** The first is metadata; the second is data because it contains more than one value
- **B.** The first is information; the second is knowledge because a time stamp was added
- **C.** The first is data; the second is information because context and meaning were added
- **D.** Both are data; information only exists once a human has read and understood a value

<details>
<summary>Show answer</summary>

**C.** The first is data; the second is information because context and meaning were added

Data becomes information when context (what, where, when) gives it meaning.

<sub>Section: Data, Information &amp; Models · id d2 · Booklet section: 1.2</sub>

</details>

### 3. What is the order of the DIKW hierarchy from bottom to top?

- **A.** Data → Knowledge → Information → Wisdom
- **B.** Wisdom → Knowledge → Information → Data
- **C.** Information → Data → Knowledge → Wisdom
- **D.** Data → Information → Knowledge → Wisdom

<details>
<summary>Show answer</summary>

**D.** Data → Information → Knowledge → Wisdom

Data is the base; adding context gives information; understanding and applying it gives knowledge, then wisdom.

<sub>Section: Data, Information &amp; Models · id d3 · Booklet section: 1.2</sub>

</details>

### 4. According to RFC 3444, what is an information model?

- **A.** A statistical model that is trained on documents in order to extract entities and their relationships
- **B.** A conceptual model of objects, attributes, relationships and their meaning, independent of implementation and protocol
- **C.** A machine-readable list of the endpoints, methods and status codes that a web service offers to its clients over the network
- **D.** A technology-specific description of tables, columns, data types and constraints for one database product

<details>
<summary>Show answer</summary>

**B.** A conceptual model of objects, attributes, relationships and their meaning, independent of implementation and protocol

Information models live at the conceptual level; data models are lower-level and implementation/technology-specific.

<sub>Section: Data, Information &amp; Models · id d4 · Booklet section: 1.4</sub>

</details>

### 5. What is a data model compared to an information model?

- **A.** A more abstract description of the same concepts that leaves out attributes and relationships between the objects
- **B.** A copy of the information model in another natural language, e.g. German instead of English
- **C.** The implementation of the concepts for a specific technology, e.g. tables, columns and types in PostgreSQL
- **D.** The documentation of the business processes in which the information is created and used

<details>
<summary>Show answer</summary>

**C.** The implementation of the concepts for a specific technology, e.g. tables, columns and types in PostgreSQL

Same concepts, concrete technology: tables, columns, types, keys, constraints.

<sub>Section: Data, Information &amp; Models · id d5 · Booklet section: 1.5, 1.4</sub>

</details>

### 6. How many data models can implement one information model?

- **A.** None directly; a data model must first be derived from the API specification, not from the information model
- **B.** At most one per organization, because two data models would make the stored data inconsistent
- **C.** Many, e.g. PostgreSQL tables, an Excel sheet and a JSON Schema can all implement the same information model
- **D.** Exactly one, because the information model already fixes tables, columns and data types unambiguously

<details>
<summary>Show answer</summary>

**C.** Many, e.g. PostgreSQL tables, an Excel sheet and a JSON Schema can all implement the same information model

One meaning, many implementations. That is why organizations can keep different databases yet agree on one shared information model.

<sub>Section: Data, Information &amp; Models · id d6 · Booklet section: 1.4, 1.5</sub>

</details>

### 7. Which notation is commonly used to draw an information model?

- **A.** tcpdump packet traces
- **B.** HTTP response headers
- **C.** UML class diagrams
- **D.** SQL INSERT statements

<details>
<summary>Show answer</summary>

**C.** UML class diagrams

UML class diagrams show classes, attributes, relationships and cardinalities without technology details.

<sub>Section: Data, Information &amp; Models · id d7 · Booklet section: 1.4</sub>

</details>

### 8. Why are information models often based on standards such as UBL, HL7 FHIR or ISO 3166?

- **A.** Because using a standard removes the need to validate incoming data against a schema
- **B.** So that independent organizations share the same definitions and achieve semantic interoperability
- **C.** Because standards guarantee that data is encrypted while it is exchanged between partners
- **D.** So that every organization is forced to use the same database product and table structure for all their data

<details>
<summary>Show answer</summary>

**B.** So that independent organizations share the same definitions and achieve semantic interoperability

Shared definitions (what is a 'customer', 'order', 'patient', 'country code') are the basis of interoperability.

<sub>Section: Data, Information &amp; Models · id d8 · Booklet section: 1.4, 1.8</sub>

</details>

### 9. What does 'interoperability' mean in data exchange?

- **A.** Both systems are written in the same programming language and use the same database
- **B.** Data can be transferred quickly because both systems are in the same data centre
- **C.** Each system keeps a full copy of the other system's data and synchronizes it nightly
- **D.** Systems can not only exchange data but also interpret it with the same meaning

<details>
<summary>Show answer</summary>

**D.** Systems can not only exchange data but also interpret it with the same meaning

Receiving bytes is not enough; both sides must understand them identically. The European Interoperability Framework names four layers: legal, organisational, semantic and technical.

<sub>Section: Data, Information &amp; Models · id d9 · Booklet section: 1.8</sub>

</details>

### 10. What is serialization?

- **A.** Splitting a large message into several TCP segments that are reassembled by the receiver
- **B.** Encrypting data with a session key so that it can be sent safely over a public network
- **C.** Assigning a consecutive number to every row so that records can be processed in order
- **D.** Converting in-memory data into a byte/text format such as JSON for storage or transmission

<details>
<summary>Show answer</summary>

**D.** Converting in-memory data into a byte/text format such as JSON for storage or transmission

json.dumps() serializes; json.loads() deserializes. In FastAPI, Pydantic does it automatically.

<sub>Section: Data, Information &amp; Models · id d10 · Booklet section: 1.7</sub>

</details>

### 11. What does JSON-LD add to plain JSON?

- **A.** A schema language that defines data types and required fields, replacing JSON Schema
- **B.** A binary encoding that makes documents smaller and faster to parse than normal JSON text in a browser
- **C.** An @context that links keys to shared vocabulary definitions, so meaning travels with the data
- **D.** A digital signature block that proves who created the document and that it is unchanged

<details>
<summary>Show answer</summary>

**C.** An @context that links keys to shared vocabulary definitions, so meaning travels with the data

JSON-LD = JSON + Linked Data. The Dataspace Protocol uses it for its messages.

<sub>Section: Data, Information &amp; Models · id d11 · Booklet section: 1.7</sub>

</details>

### 12. A receiver gets only the value 42. What are the two ways to make its meaning clear?

- **A.** Convert the value to a string before sending, or send it in binary form together with its length in bytes
- **B.** Send the value twice over different connections, or add a checksum so the receiver can detect transmission errors afterwards
- **C.** Encrypt the value with the receiver's public key, or sign it with the sender's private key before sending
- **D.** Send the meaning along with the data (self-describing), or agree on the meaning beforehand (a shared information model)

<details>
<summary>Show answer</summary>

**D.** Send the meaning along with the data (self-describing), or agree on the meaning beforehand (a shared information model)

In practice both are combined: JSON keys are small labels, and the exact definitions live in an agreed information model.

<sub>Section: Data, Information &amp; Models · id d12 · Booklet section: 1.2</sub>

</details>

### 13. What are DCAT and ODRL?

- **A.** Transport protocols standardized by the IETF for moving large datasets and policy files between connectors
- **B.** Eclipse projects that implement a catalog server and a policy engine as reusable Java components
- **C.** W3C vocabularies (information models) for data catalogs and usage policies, used by the Dataspace Protocol
- **D.** ISO standards for the classification of industrial products and for country and currency codes

<details>
<summary>Show answer</summary>

**C.** W3C vocabularies (information models) for data catalogs and usage policies, used by the Dataspace Protocol

DCAT describes datasets/catalogs; ODRL expresses permissions, prohibitions and duties.

<sub>Section: Data, Information &amp; Models · id d13 · Booklet section: 1.4, 3.5</sub>

</details>

### 14. What is deserialization?

- **A.** Decrypting a message that was encrypted with the receiver's public key
- **B.** Removing the serial numbers from records before they are sent to another system for processing
- **C.** Deleting duplicate rows that were created when a request was sent twice
- **D.** Reconstructing in-memory data from a serialized text or byte format, e.g. json.loads()

<details>
<summary>Show answer</summary>

**D.** Reconstructing in-memory data from a serialized text or byte format, e.g. json.loads()

Serialization and deserialization must use the same format on both sides.

<sub>Section: Data, Information &amp; Models · id d14 · Booklet section: 1.7</sub>

</details>
