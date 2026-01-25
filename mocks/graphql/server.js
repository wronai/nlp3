const { ApolloServer } = require('@apollo/server');
const { startStandaloneServer } = require('@apollo/server/standalone');
const { GraphQLScalarType } = require('graphql');

// =============================================================================
// Mock Data
// =============================================================================

const users = [
  { id: '1', name: 'Jan Kowalski', email: 'jan@example.com', city: 'Warszawa', role: 'ADMIN' },
  { id: '2', name: 'Anna Nowak', email: 'anna@example.com', city: 'Kraków', role: 'USER' },
  { id: '3', name: 'Piotr Wiśniewski', email: 'piotr@example.com', city: 'Gdańsk', role: 'USER' },
];

const posts = [
  { id: '1', title: 'GraphQL Introduction', content: 'GraphQL is a query language...', authorId: '1', published: true, createdAt: '2026-01-15T10:00:00Z' },
  { id: '2', title: 'REST vs GraphQL', content: 'Comparing two approaches...', authorId: '1', published: true, createdAt: '2026-01-18T14:30:00Z' },
  { id: '3', title: 'Draft Post', content: 'Work in progress...', authorId: '2', published: false, createdAt: '2026-01-20T09:00:00Z' },
];

const comments = [
  { id: '1', postId: '1', authorId: '2', text: 'Great article!', createdAt: '2026-01-16T08:00:00Z' },
  { id: '2', postId: '1', authorId: '3', text: 'Very helpful, thanks!', createdAt: '2026-01-17T12:00:00Z' },
  { id: '3', postId: '2', authorId: '3', text: 'I prefer GraphQL', createdAt: '2026-01-19T16:00:00Z' },
];

// =============================================================================
// Type Definitions
// =============================================================================

const typeDefs = `#graphql
  scalar DateTime

  enum Role {
    ADMIN
    USER
    GUEST
  }

  enum PostStatus {
    PUBLISHED
    DRAFT
    ARCHIVED
  }

  type User {
    id: ID!
    name: String!
    email: String!
    city: String
    role: Role!
    posts: [Post!]!
    comments: [Comment!]!
    postCount: Int!
  }

  type Post {
    id: ID!
    title: String!
    content: String!
    author: User!
    published: Boolean!
    status: PostStatus!
    comments: [Comment!]!
    commentCount: Int!
    createdAt: DateTime!
  }

  type Comment {
    id: ID!
    post: Post!
    author: User!
    text: String!
    createdAt: DateTime!
  }

  type Query {
    # Users
    users(role: Role, city: String): [User!]!
    user(id: ID!): User
    
    # Posts
    posts(published: Boolean, authorId: ID, limit: Int, offset: Int): [Post!]!
    post(id: ID!): Post
    
    # Comments
    comments(postId: ID!): [Comment!]!
    
    # Stats
    stats: Stats!
  }

  type Stats {
    totalUsers: Int!
    totalPosts: Int!
    totalComments: Int!
    publishedPosts: Int!
  }

  type Mutation {
    createUser(input: CreateUserInput!): User!
    updateUser(id: ID!, input: UpdateUserInput!): User
    deleteUser(id: ID!): Boolean!
    
    createPost(input: CreatePostInput!): Post!
    publishPost(id: ID!): Post
    
    createComment(input: CreateCommentInput!): Comment!
  }

  input CreateUserInput {
    name: String!
    email: String!
    city: String
    role: Role = USER
  }

  input UpdateUserInput {
    name: String
    email: String
    city: String
    role: Role
  }

  input CreatePostInput {
    title: String!
    content: String!
    authorId: ID!
    published: Boolean = false
  }

  input CreateCommentInput {
    postId: ID!
    authorId: ID!
    text: String!
  }

  type Subscription {
    postCreated: Post!
    commentAdded(postId: ID): Comment!
  }
`;

// =============================================================================
// Resolvers
// =============================================================================

const resolvers = {
  DateTime: new GraphQLScalarType({
    name: 'DateTime',
    description: 'DateTime scalar',
    serialize(value) { return value; },
    parseValue(value) { return value; },
    parseLiteral(ast) { return ast.value; },
  }),

  Query: {
    users: (_, { role, city }) => {
      let result = [...users];
      if (role) result = result.filter(u => u.role === role);
      if (city) result = result.filter(u => u.city === city);
      return result;
    },
    user: (_, { id }) => users.find(u => u.id === id),
    
    posts: (_, { published, authorId, limit = 10, offset = 0 }) => {
      let result = [...posts];
      if (published !== undefined) result = result.filter(p => p.published === published);
      if (authorId) result = result.filter(p => p.authorId === authorId);
      return result.slice(offset, offset + limit);
    },
    post: (_, { id }) => posts.find(p => p.id === id),
    
    comments: (_, { postId }) => comments.filter(c => c.postId === postId),
    
    stats: () => ({
      totalUsers: users.length,
      totalPosts: posts.length,
      totalComments: comments.length,
      publishedPosts: posts.filter(p => p.published).length,
    }),
  },

  Mutation: {
    createUser: (_, { input }) => {
      const newUser = {
        id: String(users.length + 1),
        ...input,
        role: input.role || 'USER',
      };
      users.push(newUser);
      return newUser;
    },
    updateUser: (_, { id, input }) => {
      const index = users.findIndex(u => u.id === id);
      if (index === -1) return null;
      users[index] = { ...users[index], ...input };
      return users[index];
    },
    deleteUser: (_, { id }) => {
      const index = users.findIndex(u => u.id === id);
      if (index === -1) return false;
      users.splice(index, 1);
      return true;
    },
    
    createPost: (_, { input }) => {
      const newPost = {
        id: String(posts.length + 1),
        ...input,
        createdAt: new Date().toISOString(),
      };
      posts.push(newPost);
      return newPost;
    },
    publishPost: (_, { id }) => {
      const post = posts.find(p => p.id === id);
      if (!post) return null;
      post.published = true;
      return post;
    },
    
    createComment: (_, { input }) => {
      const newComment = {
        id: String(comments.length + 1),
        ...input,
        createdAt: new Date().toISOString(),
      };
      comments.push(newComment);
      return newComment;
    },
  },

  User: {
    posts: (user) => posts.filter(p => p.authorId === user.id),
    comments: (user) => comments.filter(c => c.authorId === user.id),
    postCount: (user) => posts.filter(p => p.authorId === user.id).length,
  },

  Post: {
    author: (post) => users.find(u => u.id === post.authorId),
    comments: (post) => comments.filter(c => c.postId === post.id),
    commentCount: (post) => comments.filter(c => c.postId === post.id).length,
    status: (post) => post.published ? 'PUBLISHED' : 'DRAFT',
  },

  Comment: {
    post: (comment) => posts.find(p => p.id === comment.postId),
    author: (comment) => users.find(u => u.id === comment.authorId),
  },
};

// =============================================================================
// Server
// =============================================================================

const server = new ApolloServer({
  typeDefs,
  resolvers,
});

const PORT = parseInt(process.env.PORT || '4000');

startStandaloneServer(server, {
  listen: { port: PORT },
}).then(({ url }) => {
  console.log(`🚀 GraphQL Mock API running at ${url}`);
});
