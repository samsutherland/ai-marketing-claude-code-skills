# Spec: AdAttributionKit postback endpoint in streekaAPI

**For:** a coding agent working in `~/git/streekaAPI`
**Owner:** Sam · **Written:** 2026-11-11
**Companion:** `spec-adattributionkit-2026-11-09.md` (the iOS side). That spec declares this
endpoint's domain in the app's Info.plist.

Read `streekaAPI/AGENTS.md` first. Its rules apply: update `OpenApi/openapi.json`, and update
the function trigger counts in `.github/workflows/azure-deploy.yml` and
`utils/validate-flex-function-inventory.sh`.

## Goal

Receive the copy of each winning ad-attribution postback that Apple sends to Streeka, and
store it raw so it can be reconciled against RevenueCat later. No processing, no dashboards.

## Before writing code

- **Verify against Apple's current AdAttributionKit docs, not from memory:** the exact
  well-known path Apple POSTs to (expected to be under `/.well-known/appattribution/`), the
  request body format, and how to verify the postback signature (Apple's public key, JWS or
  otherwise). Put the doc links in the PR.
- **Domain: ask Sam before building.** The proposal is `api.streeka.com` as a custom domain on
  the APIM instance. Apple POSTs to the well-known path at the **root** of the domain the app
  declares, and that domain gets compiled into the app, so it has to be settled first. DNS for
  `streeka.com` may not be under this repo's control. If it isn't, list the records Sam needs
  to add.

## What to build

Follow the existing Garmin webhook pattern (`Endpoints/Garmin/GarminFunctions.cs`, the
`garmin` API in `infra/modules/apim.bicep`).

**1. Function** (`Endpoints/Attribution/AttributionPostbackFunction.cs`)
- HTTP trigger, POST only, `AuthorizationLevel.Anonymous`. Use an internal route such as
  `attribution/postback`.
- Read the raw body. Write it to storage (below). Return **200** with an empty body.
- Return 200 even if the signature fails to verify; store it with `verified: false`. Return
  a non-2xx only if the write to storage fails, so Apple retries.
- Reject bodies over 64 KB with 413. Postbacks are small.
- Log the receipt and the verification result. Never log the full body at Information level.

**2. Storage:** the Azure Table Storage account the API already uses (see
`Helpers/TableBootstrapper.cs`). New table `AdAttributionPostbacks`, created the same way
`ChatState` is.
- PartitionKey: `yyyy-MM` of received time. RowKey: a new GUID.
- Columns: `ReceivedAtUtc`, `RawBody` (the string exactly as received), `Verified` (bool),
  `VerifyError` (string, nullable), `Environment`.
- Append only. No updates, no deletes, no parsing into columns. Parsing comes later and can
  be redone from the raw body.
- Do not use the SQL database or EF for this.

**3. Easy Auth:** add the internal route to `excludedPaths` in `infra/easyAuthConfig.bicep`,
next to the Garmin entries. Apple sends no auth header.

**4. APIM** (`infra/modules/apim.bicep`)
- A new API (e.g. `streeka-attribution-${environment}`) with `subscriptionRequired: false`,
  whose public path matches Apple's well-known path and whose backend is the Function route.
- Apply a rate-limit policy like `garminRateLimitPolicyXml`. Set it loose enough for Apple's
  retries; a few hundred requests an hour is plenty at Streeka's volume.
- Allow POST only.

**5. Custom domain** (once Sam confirms the domain): add it to APIM with a managed
certificate, in Bicep, for **test and prod as separate hostnames** (e.g.
`api-test.streeka.com` and `api.streeka.com`). Don't put test postbacks into prod.

## Out of scope

Parsing postbacks, joining to users or RevenueCat, any reporting, and any change to existing
endpoints or auth.

## Done when

1. Unit tests cover: a valid body is stored and returns 200; an oversized body returns 413;
   a storage failure returns non-2xx; a failed signature still stores with `Verified=false`.
2. On the **test** environment: a `curl -X POST` to the public well-known URL, with no auth
   header and no subscription key, returns 200 and a row appears in `AdAttributionPostbacks`.
3. A test postback from Apple's AdAttributionKit developer tools, sent from a device running
   the iOS debug build, lands in the test table.
4. OpenAPI spec and function trigger counts are updated, and the deploy inventory gate passes.
5. The PR states: the verified path and doc links, the domain used, any DNS records Sam has to
   add, and how signature verification was done (or why it wasn't).

## Constraints

- Don't deploy to prod or change DNS without Sam's sign-off.
- Don't loosen auth on any existing route.
- No new Azure resources besides the table, the APIM API, and the custom hostname.
