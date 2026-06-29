import { config, fields, collection } from '@keystatic/core';

export default config({
  storage: {
    kind: 'local',
  },
  collections: {
    posts: collection({
      label: 'Posts',
      slugField: 'title',
      path: 'src/content/posts/*',
      format: { contentField: 'content' },
      schema: {
        title: fields.slug({ name: { label: 'Title' } }),
        pubDate: fields.date({ label: 'Publish Date' }),
        description: fields.text({ label: 'Description', multiline: true }),
        tags: fields.array(fields.text({ label: 'Tag' }), { 
          label: 'Tags', 
          itemLabel: props => props.value 
        }),
        downloadUrl: fields.url({ label: 'Download URL' }),
        buyUrl: fields.url({ label: 'Buy URL' }),
        content: fields.markdoc({ 
          label: 'Content', 
          extension: 'md' 
        }),
      },
    }),
  },
});
