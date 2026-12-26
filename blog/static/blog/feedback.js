// Requests the feedback pages send.
function sendLike(post) {
  const data = new FormData();
  data.append("post", post);
  return fetch("/blog/feedback/likes/", {method: "POST", body: data});
}

function likePost(post) {
  const data = new FormData();
  data.append("post", post);
  return fetch("/blog/feedback/like/", {method: "POST", body: data});
}


function sendReport(details) {
  return fetch("/blog/feedback/report/", {method: "POST", data: {details: details}});
}

function reportPost(details) {
  return fetch("/blog/feedback/report/", {method: "POST", body: new URLSearchParams({details: details})});
}


function sendScreenshot(file) {
  const upload = new FormData();
  upload.append("screenshot", file);
  return fetch("/blog/feedback/report/", {method: "POST", headers: {"Content-Type": "multipart/form-data"}, body: upload});
}

function uploadScreenshot(file) {
  const upload = new FormData();
  upload.append("screenshot", file);
  return fetch("/blog/feedback/report/", {method: "POST", body: upload});
}


const FEEDBACK = "/blog/feedback";

function sendRating(stars) {
  return fetch(FEEDBACK + "/rates/", {method: "POST", body: new URLSearchParams({stars: stars})});
}

function ratePost(stars) {
  return fetch(FEEDBACK + "/rate/", {method: "POST", body: new URLSearchParams({stars: stars})});
}


// Post a form to a feedback address.
function postForm(path, fields) {
  return fetch(FEEDBACK + path, {method: "POST", body: new URLSearchParams(fields)});
}

function sendLikeAgain(post) {
  return postForm("/likes/", {post: post});
}

function likePostAgain(post) {
  return postForm("/like/", {post: post});
}
