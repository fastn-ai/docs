---
description: "Supadata turns videos and websites into data. Get video transcripts and metadata, extract video data and crawl websites."
hidden: true
---

# Supadata

<img src="../../.gitbook/assets/connectors/lg/supadata.png" alt="Supadata logo">

| | |
| --- | --- |
| **Category** | [Search and web](README.md) |
| **Website** | [supadata.ai](https://supadata.ai) |
| **Authentication** | API key |
| **Slug** | `supadata` |
| **On fastn.ai** | [Embed Supadata in your product](https://fastn.ai/integrations/supadata) |

## Setup

Your customers enter their API key for Supadata when they connect. Nothing else needs setting up.

## Connect in Fastn

Your customers connect Supadata from your widget. To connect an account yourself:

1. Go to **Build → Integrations → Connectors** and search for **Supadata**.
2. Select **Connect** on the Supadata card.

   <figure><img src="../../.gitbook/assets/connector-guides/fastn/connect-search.png" alt="The Connectors page in Fastn with ServiceNow typed in the search box and the ServiceNow card showing a Connect button"><figcaption><p>Search for the connector, then select Connect on its card. ServiceNow is shown here.</p></figcaption></figure>

3. Fill in the fields the form asks for, using the values from [Setup](#setup) above. Then select **Connect**.

   <figure><img src="../../.gitbook/assets/connector-guides/fastn/connect-credentials.png" alt="The Connect ServiceNow dialog with an optional account name and the Instance, Username and Password fields, and Cancel and Connect buttons"><figcaption><p>A connect form that asks for credentials. Each connector asks for its own fields.</p></figcaption></figure>

4. Check that the connection appears under **Operate → Connections** with the status `Active`. Your workflows can now use Supadata's actions.

For more detail, see [Connect an app](../../build/connectors/connect-an-app.md).

## Actions

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Create Video Extraction</td><td><code>createExtract</code></td><td>Starts an AI job that analyzes a video on YouTube, TikTok, Instagram, X or Facebook, or a media file URL, and extracts structured data described by a prompt, a JSON Schema or both. Poll Get Video Extraction Result with the returned job ID. Costs 5 credits per started minute of video, minimum 5.</td></tr><tr><td>Create Website Crawl</td><td><code>createCrawl</code></td><td>Starts a crawl job that extracts Markdown content from pages across a website, up to a page limit. Poll Get Crawl Result with the returned job ID. Costs 1 credit per crawled page.</td></tr><tr><td>Create YouTube Transcript Batch</td><td><code>createYoutubeTranscriptBatch</code></td><td>Creates a batch job that fetches transcripts for multiple YouTube videos given as a list of video IDs or URLs, a playlist or a channel. Provide exactly one of Video IDs, Playlist or Channel. Playlist and channel batches include regular videos only. Poll Get YouTube Batch Result with the returned job ID. Costs 1 credit per video.</td></tr><tr><td>Create YouTube Video Metadata Batch</td><td><code>createYoutubeVideoBatch</code></td><td>Creates a batch job that fetches metadata for multiple YouTube videos given as a list of video IDs or URLs, a playlist or a channel. Provide exactly one of Video IDs, Playlist or Channel. Playlist and channel batches include regular videos only. Poll Get YouTube Batch Result with the returned job ID. Costs 1 credit per video.</td></tr><tr><td>Get Account Information</td><td><code>getAccount</code></td><td>Retrieves the Supadata organization for the API key with its subscription plan, credit allowance for the billing period and credits used so far. This request does not consume credits.</td></tr><tr><td>Get Crawl Result</td><td><code>getCrawl</code></td><td>Retrieves the status of a website crawl job and, once completed, the Markdown content of the crawled pages. Use skip to page through large results. Polling does not consume credits.</td></tr><tr><td>Get Media Metadata</td><td><code>getMetadata</code></td><td>Retrieves unified metadata for a post or video on YouTube, TikTok, Instagram, X or Facebook, including author, engagement statistics, media details, tags and publish time. Costs 1 credit.</td></tr><tr><td>Get Transcript</td><td><code>getTranscript</code></td><td>Retrieves the transcript of a video on YouTube, TikTok, Instagram, X or Facebook, or of a public media file URL, fetching an existing transcript or generating one with AI. Large videos return a job ID instead; poll Get Transcript Result. Costs 1 credit for a native transcript or 2 credits per generated minute.</td></tr><tr><td>Get Transcript Result</td><td><code>getTranscriptJob</code></td><td>Retrieves the status and, when completed, the transcript of an asynchronous transcript job. Polling does not consume credits.</td></tr><tr><td>Get Video Extraction Result</td><td><code>getExtractJob</code></td><td>Retrieves the status and, when completed, the structured data of an AI video extraction job, plus the AI-generated schema when none was supplied. Polling does not consume credits.</td></tr></tbody></table>

<details>

<summary>View 11 more actions</summary>

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Get YouTube Batch Result</td><td><code>getYoutubeBatch</code></td><td>Retrieves the status, progress statistics and per-video results of a YouTube transcript or video metadata batch job. Use limit and offset to page through a completed batch. Polling does not consume credits.</td></tr><tr><td>Get YouTube Channel</td><td><code>getYoutubeChannel</code></td><td>Retrieves metadata for a YouTube channel, including name, handle, description, subscriber, video and view counts, thumbnail and banner.</td></tr><tr><td>Get YouTube Playlist</td><td><code>getYoutubePlaylist</code></td><td>Retrieves metadata for a YouTube playlist, including title, description, video count, view count, last update time and owning channel.</td></tr><tr><td>Get YouTube Transcript</td><td><code>getYoutubeTranscript</code></td><td>Retrieves the transcript of a YouTube video as timed segments or plain text. If the requested language is unavailable, the first available language is returned. Provide either a video URL or a video ID. Costs 1 credit.</td></tr><tr><td>Get YouTube Video</td><td><code>getYoutubeVideo</code></td><td>Retrieves metadata for a YouTube video, including title, description, duration, channel, tags, thumbnail, upload date, view and like counts, and the languages its transcript is available in.</td></tr><tr><td>List YouTube Channel Videos</td><td><code>listYoutubeChannelVideos</code></td><td>Lists video IDs from a YouTube channel, split into regular videos, Shorts and live streams, optionally limited to one type.</td></tr><tr><td>List YouTube Playlist Videos</td><td><code>listYoutubePlaylistVideos</code></td><td>Lists the video IDs in a YouTube playlist, split into regular videos, Shorts and live streams.</td></tr><tr><td>Map Website</td><td><code>mapWebsite</code></td><td>Scans a website and returns the URLs found across it, useful for building a sitemap or choosing pages to scrape. Costs 1 credit.</td></tr><tr><td>Scrape Web Page</td><td><code>scrapeWebPage</code></td><td>Scrapes a web page and returns its content as Markdown with the page name, description, character count and the links found on it. Costs 1 credit.</td></tr><tr><td>Search YouTube</td><td><code>searchYoutube</code></td><td>Searches YouTube for videos, channels, playlists and movies with filters for upload date, type, duration, special feature and sort order. Without a limit a single page of about 20 results is returned with a next page token (1 credit); with a limit results are paginated automatically at 1 credit per 20 results.</td></tr><tr><td>Translate YouTube Transcript</td><td><code>translateYoutubeTranscript</code></td><td>Translates the transcript of a YouTube video into the requested language and returns it as timed segments or plain text. Provide either a video URL or a video ID. Costs 30 credits per minute of transcript.</td></tr></tbody></table>

</details>

