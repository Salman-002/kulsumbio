# Streamlit deployment

The public app is a read-only snapshot. It does not read or save visitors' browser
data, and local edits do not automatically update the deployed site.

To update the public snapshot, update the approved public values in
`src/WebsiteApp.tsx` in the parent project, run `npm run bundle:streamlit` from
the parent project, and commit and push the updated `app_bundle.html` here.
Review the data before publishing; do not copy the local database or owner token.
