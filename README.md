# Civitatis Reviews Scraper: Python & JavaScript examples

Download reviews of Civitatis tours and activities as JSON, CSV or Excel, with the original text, the translation and the provider's reply.

These examples use the [Civitatis Reviews Scraper](https://apify.com/knagymate/civitatis-reviews-scraper), a hosted Actor on Apify. You need a free Apify account and an API token; you don't have to host anything. The repository holds client examples only, the Actor itself runs on Apify.

> **Disclosure:** I am the author and maintainer of this Actor. This project is independent and is not affiliated with or endorsed by Civitatis.

## What you get

- Rating and date of every review
- Original text, and the translation where Civitatis shows one
- City or country of the reviewer and who they traveled with
- The provider's reply, when there is one
- Several activity pages in one run
- Works with the English, Spanish, Mexican, Argentinian, French, Italian, Brazilian and Portuguese versions of the site

All fields are described in [FIELDS.md](FIELDS.md). [sample/sample.csv](sample/sample.csv) has 32 real rows. Names, IDs, profile links and reply texts of people are removed, dates are cut to the day and long texts are shortened.

## Who it is for

- **Attractions and tour operators:** follow new visitor reviews of your own tickets and tours
- **Product managers at ticket sellers:** see what visitors complain about before you change a ticket, an entry slot or a meeting point
- **Competitor monitoring:** compare what visitors praise and criticise at similar attractions
- **Academic NLP and sentiment research:** collect review texts with ratings and dates as labels

## Quick start

Set your token first. You find it in the [Apify Console](https://console.apify.com/settings/integrations).

```bash
export APIFY_TOKEN=your_token
```

### Python

```bash
cd examples
pip install -r requirements.txt
python quickstart.py
```

```python
import os
from decimal import Decimal

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    "startUrls": [
        {
            "url": "https://www.civitatis.com/en/rome/colosseum-roman-forum-palatine-hill-guided-tour/"
        }
    ],
    "maxReviewsPerPlace": 50
}

# max_total_charge_usd stops the run before it can cost more than this.
run = client.actor("knagymate/civitatis-reviews-scraper").call(run_input=run_input, max_total_charge_usd=Decimal("0.50"))

for item in client.dataset(run.default_dataset_id).iterate_items():
    print(item.get("reviewDate"), item.get("rating"), item.get("commentTranslated"))

print("Dataset ID for to_csv.py:", run.default_dataset_id)
```

### JavaScript

```bash
cd examples
npm install
node quickstart.js
```

```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
  startUrls: [
    {
      url: "https://www.civitatis.com/en/rome/colosseum-roman-forum-palatine-hill-guided-tour/"
    }
  ],
  maxReviewsPerPlace: 50
};

// maxTotalChargeUsd stops the run before it can cost more than this.
const run = await client.actor('knagymate/civitatis-reviews-scraper').call(input, { maxTotalChargeUsd: 0.5 });

const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const item of items) {
  console.log(item.reviewDate, item.rating, item.commentTranslated);
}
```

### Save as CSV or Excel

```bash
python to_csv.py <dataset ID> results.csv
python to_csv.py <dataset ID> results.xlsx
```

## What it costs

You pay per result plus a small start fee. ~1,000 reviews ≈ $5.00 on the Free plan.

| Results | Free plan | Gold plan and above, about |
|---|---|---|
| 50 reviews | $0.25 | $0.10 |
| 1,000 reviews | $5.00 | $2.00 |
| 10,000 reviews | $50.00 | $20.00 |

Prices as of December 2026; the [Store page](https://apify.com/knagymate/civitatis-reviews-scraper) always shows the current ones. The examples stop at 50 reviews, and the quick start scripts also set a $0.50 limit per run.

## Use cases

Paste one of these inputs into the Actor's JSON input in Apify Console, or use it as the input in the scripts above. The dates are examples, so set your own.

| Use case | What it does | Input | Store |
|---|---|---|---|
| Monitor new reviews | Reviews since the start of a month. Move the date forward every month. | [monitor-new-reviews.json](examples/monitor-new-reviews.json) | [Run it](https://apify.com/knagymate/civitatis-reviews-scraper) |
| Reviews on the French site | The same Actor reads every language version of Civitatis. The text is in `commentTranslated`. | [french-site.json](examples/french-site.json) | [Run it](https://apify.com/knagymate/civitatis-reviews-scraper) |
| Build a Spanish review sample | Reviews from the Spanish site, for text analysis in Spanish. The text is in `commentTranslated`. | [spanish-nlp-sample.json](examples/spanish-nlp-sample.json) | [Run it](https://apify.com/knagymate/civitatis-reviews-scraper) |
| Read Spanish reviews in English | The English site shows many reviews in translation; the source text is in `commentOriginal`. | [english-translations.json](examples/english-translations.json) | [Run it](https://apify.com/knagymate/civitatis-reviews-scraper) |
| Compare two activities | The skip-the-line ticket of the Vatican Museums and a Vatican City tour in one run. | [compare-activities.json](examples/compare-activities.json) | [Run it](https://apify.com/knagymate/civitatis-reviews-scraper) |

## FAQ

**What are the limits?** Add as many activity URLs as you need. `maxReviewsPerPlace` applies to each URL and is 100 by default. Civitatis serves at most 2,000 reviews per activity.

**Which field has the text?** `commentTranslated` has the text in the language of the page you used. `commentOriginal` is filled only when Civitatis shows a translation, with the text as the visitor wrote it.

**How exact is the date filter?** `cutoffDate` works by month: any day is read as the first day of its month.

**Can I sort the reviews?** There is no sort option. Sort the exported file by `rating` or `reviewDate`.

**Which formats can I export?** JSON, CSV, Excel, XML, HTML and RSS from Apify Console or the API, or CSV and Excel with `to_csv.py`.

**How fresh is the data?** Every run reads the site when it starts, so the results show what was public at that moment. Schedule the Actor in Apify Console to keep a dataset current. The sample file is a fixed snapshot.

**Am I allowed to use the data?** The Actor returns publicly visible data. You are responsible for complying with the terms of Civitatis and with the privacy laws that apply to you, especially if you store fields marked as personal in FIELDS.md.

## Related Actors by the same author

- [GuruWalk Reviews Scraper](https://apify.com/knagymate/guruwalk-reviews-scraper): walking tour reviews from GuruWalk, with guide responses and five category scores per tour.
- [Tiqets Reviews Scraper](https://apify.com/knagymate/tiqets-reviews-scraper): reviews of museums, attractions and guided tours on Tiqets, in 17 languages.
- [Headout Reviews Scraper](https://apify.com/knagymate/headout-reviews-scraper): customer reviews of tours, attractions and museum tickets on Headout.
- [Musement Reviews Scraper](https://apify.com/knagymate/musement-reviews-scraper): activity and attraction reviews from Musement and TUI Musement, with reviewer country and traveler type.
- [Atrápalo Reviews Scraper](https://apify.com/knagymate/atrapalo-reviews-scraper): reviews of hotels, activities, shows and trips from Atrápalo.

## License

The example code is available under the [MIT license](LICENSE). The license does not cover the sample data in `sample/` or the Apify Actor itself. Sample data is included only to show the output format.
