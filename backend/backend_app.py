from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Enable Cross-Origin Requests for frontend or Postman

# -------------------
# Hardcoded list of blog posts
# -------------------
POSTS = [
    {"id": 1, "title": "First post", "content": "This is the first post."},
    {"id": 2, "title": "Second post", "content": "This is the second post."},
]

# -------------------
# GET endpoint: get all posts, optionally sorted
# -------------------
@app.route('/api/posts', methods=['GET'])
def get_posts():
    # Get query parameters for sorting
    sort_field = request.args.get("sort")      # "title" or "content"
    sort_direction = request.args.get("direction", "asc")  # "asc" or "desc", default asc

    # Validate query parameters
    if sort_field and sort_field not in ["title", "content"]:
        return jsonify({"error": "Invalid sort field. Must be 'title' or 'content'."}), 400
    if sort_direction not in ["asc", "desc"]:
        return jsonify({"error": "Invalid direction. Must be 'asc' or 'desc'."}), 400

    # Make a copy of POSTS to avoid modifying original order
    result = POSTS.copy()

    # Apply sorting if sort_field is provided
    if sort_field:
        reverse = True if sort_direction == "desc" else False
        result.sort(key=lambda post: post[sort_field].lower(), reverse=reverse)

    return jsonify(result), 200

# -------------------
# POST endpoint: add a new post
# -------------------
@app.route('/api/posts', methods=['POST'])
def create_post():
    data = request.get_json()

    # Check if JSON body exists
    if not data:
        return jsonify({"error": "Request body must be JSON"}), 400

    title = data.get("title")
    content = data.get("content")

    # Validate required fields
    missing_fields = []
    if not title:
        missing_fields.append("title")
    if not content:
        missing_fields.append("content")
    if missing_fields:
        return jsonify({"error": f"Missing fields: {', '.join(missing_fields)}"}), 400

    # Generate a new unique ID
    new_id = max([post["id"] for post in POSTS], default=0) + 1

    new_post = {"id": new_id, "title": title, "content": content}

    POSTS.append(new_post)

    return jsonify(new_post), 201  # 201 Created

# -------------------
# DELETE endpoint: delete a post by ID
# -------------------
@app.route('/api/posts/<int:post_id>', methods=['DELETE'])
def delete_post(post_id):
    global POSTS
    # Find the post by ID
    post_to_delete = next((post for post in POSTS if post["id"] == post_id), None)
    if not post_to_delete:
        return jsonify({"error": f"Post with id {post_id} not found."}), 404

    # Remove the post from the list
    POSTS = [post for post in POSTS if post["id"] != post_id]

    return jsonify({"message": f"Post with id {post_id} has been deleted successfully."}), 200

# -------------------
# PUT endpoint: update a post by ID
# -------------------
@app.route('/api/posts/<int:post_id>', methods=['PUT'])
def update_post(post_id):
    data = request.get_json()

    # Check if JSON body exists
    if not data:
        return jsonify({"error": "Request body must be JSON"}), 400

    # Find post by ID
    post_to_update = next((post for post in POSTS if post["id"] == post_id), None)
    if not post_to_update:
        return jsonify({"error": f"Post with id {post_id} not found."}), 404

    # Update fields if provided; otherwise keep old values
    title = data.get("title")
    content = data.get("content")

    if title:
        post_to_update["title"] = title
    if content:
        post_to_update["content"] = content

    return jsonify(post_to_update), 200  # 200 OK

# -------------------
# GET endpoint: search posts by title or content
# -------------------
@app.route('/api/posts/search', methods=['GET'])
def search_posts():
    # Get query parameters from URL
    title_query = request.args.get("title", "").lower()
    content_query = request.args.get("content", "").lower()

    # Filter posts
    filtered_posts = []
    for post in POSTS:
        title_match = title_query in post["title"].lower() if title_query else False
        content_match = content_query in post["content"].lower() if content_query else False
        if title_match or content_match:
            filtered_posts.append(post)

    # Return list of matching posts (empty list if none match)
    return jsonify(filtered_posts), 200

# -------------------
# Run the app
# -------------------
if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5002, debug=True)