# When Meta refuses: what is wrong and who fixes it

Read when the ad accounts list is empty, a call says the account must be connected again, or a
preview's `networkIssues` names the account, the Page, a role or a payment method.

Meta's refusals come with a number. Match the number first, the words second. Give the user one
message per problem: what is wrong in one line naming the account or Page, who can fix it, the
clicks from the link, and "tell me when it is done and I will check again". After the fix, read
`picsart_ads_accounts` again before anything else.

## Fixed by connecting again

| What Meta says | What to do |
|---|---|
| The sign-in expired, was revoked or lost a permission (code 190; `#200`, `#10`) | Open `picsart_ads_connect` once. The panel still shows the account as connected, with a Sign in again button: the user presses it and signs in. Their message that they signed in again means go back to the call that was refused; the accounts list cannot show the renewal. Repeat that call, unless it was a go-live or a change: a failed one has used up the user's press, so open its card again (`picsart_ads_campaign_show` for a go-live, `picsart_ads_campaign_edit_preview` for a change) and wait for the press. If the same refusal returns after that, stop and say so: a second reconnect will not help |

## Fixed by the user, in Meta's own pages

`<id>` is the ad account's number without `act_`.

| What Meta says | What is wrong | Where the user fixes it |
|---|---|---|
| `1359188`, or an unpaid balance | The ad account has no payment method, or owes money | `https://business.facebook.com/billing_hub/payment_settings/?asset_id=<id>` |
| `1713092`, `1815694` | The user may view the ad account but not run ads on it | Business settings, Ad accounts, the account, assign "Manage campaigns". An admin of the business does it |
| The Page is not offered at sign-in | The user has no "Create ads" task on the Page | Business settings, Pages, the Page, assign "Create ads" |
| `1815199` | The Instagram account is not assigned to the ad account. Linking it to the Page is not enough | Business settings, Instagram accounts, Connected assets, Add assets, Ad accounts |
| `1404163` | The ad account is disabled or restricted | Account Quality: `https://business.facebook.com/business-support-home/` |
| `2490427`, `2490468` | The ad was rejected in review | Account Quality shows the policy and offers a review request |
| `1870034`, `1870090` | Custom Audience terms not accepted | `https://business.facebook.com/ads/manage/customaudiences/tos/?act=<id>` |
| `1870092` | Business Tools terms not accepted | Events Manager asks for them on opening |
| `2708008` | A special category needs the advertiser's identity confirmed | `https://www.facebook.com/id` |
| `3858152` | An ad for the European Union names no beneficiary and payer | Not fixable from this form: say so |

An empty list of ad accounts means the Facebook login has a role on no ad account. Connecting
again changes nothing. The user needs their own ad account (Meta Ads Manager creates one on first
visit) or a role on their business's account.

## Fixed in the draft

| What Meta says | Change |
|---|---|
| `1885272`, `1885650` budget too low | Raise the daily budget to the account's minimum, which the form shows; the user types it |
| `1870165` | The youngest age is under 18 |
| `3858258`, `324` | Meta could not fetch the image: use the URL exactly as Picsart returned it |
| "The link field is required" | The page a click opens is missing |

## Wait, do not retry

A temporary block (`1404078`, `2859015`), a rate limit (`#17`, `#613`, `#80004`) or a server
error: say Meta is not answering and try the same read once later. "This feature is not enabled"
(`#3`) is not the user's problem and no setting fixes it: say ads are not available for this
account right now.
