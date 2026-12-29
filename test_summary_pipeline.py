
from pipelines.summary_pipeline import (
    retrieve_all_document_chunks,
    group_document_chunks,
    generate_summary
)


DOCUMENT_ID = "f97dc9e0-f70d-42b5-b6e1-58cd09789383"


print("\n" + "=" * 60)
print("STUDYGEN SUMMARY PIPELINE TEST")
print("=" * 60)


# TEST 1: Retrieve all document chunks
print("\nTEST 1: Retrieving document chunks...")

documents = retrieve_all_document_chunks(DOCUMENT_ID)

assert len(documents) > 0, "No chunks retrieved."

print("Total chunks:", len(documents))
print("TEST 1 PASSED")


# TEST 2: Verify page ordering
print("\nTEST 2: Checking page ordering...")

pages = [
    item["metadata"].get("page")
    for item in documents
]

assert pages == sorted(pages), "Incorrect page ordering."

source_pages = sorted({
    page + 1 for page in pages
    if isinstance(page, int)
})

print("Original PDF pages:", source_pages)
print("TEST 2 PASSED")


# TEST 3: Verify page-aware grouping
print("\nTEST 3: Testing page-aware grouping...")

groups = group_document_chunks(documents)

assert len(groups) > 0, "No groups created."

grouped_pages = set()

for index, group in enumerate(groups, start=1):

    assert isinstance(group, dict)
    assert "context" in group
    assert "source_pages" in group

    assert group["context"].strip()
    assert group["source_pages"]

    grouped_pages.update(group["source_pages"])

    print(
        f"Group {index}: "
        f"{len(group['context'])} characters | "
        f"Pages: {group['source_pages']}"
    )


assert grouped_pages == set(source_pages), (
    "Some original pages are missing from the groups."
)

print("All original pages are represented.")
print("TEST 3 PASSED")


# TEST 4: Generate final summary
print("\nTEST 4: Generating one-page summary...")

result = generate_summary(DOCUMENT_ID)

assert result["summary"].strip(), "Summary is empty."

assert result["source_pages"] == source_pages

assert result["total_chunks"] == len(documents)

assert result["total_groups"] == len(groups)

print("\nGENERATED SUMMARY")
print("-" * 60)
print(result["summary"])

print("\nSUMMARY DETAILS")
print("-" * 60)
print("Total chunks:", result["total_chunks"])
print("Total groups:", result["total_groups"])
print("Source pages:", result["source_pages"])

print("TEST 4 PASSED")


# TEST 5: Invalid document ID
print("\nTEST 5: Testing invalid document ID...")

try:
    generate_summary("")
    raise AssertionError("Empty document ID was accepted.")

except ValueError:
    print("Empty document ID correctly rejected.")

print("TEST 5 PASSED")


print("\n" + "=" * 60)
print("ALL SUMMARY PIPELINE TESTS PASSED")
print("=" * 60)
