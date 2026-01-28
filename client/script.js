let fileInput = document.getElementById("fileInput")
let images = document.getElementById("images")
fileInput.addEventListener("change", (event) => {
    const fileReader = new FileReader();
    fileReader.readAsArrayBuffer(event.target.files[0]);
    fileReader.onload = () => {
        let res = fetch("127.0.0.1:5000/api/getSimilarImagesData", {body: JSON.stringify({"data": fileReader.result})});
        let json = JSON.parse(res);
        for (var i = 0; i < json.length; i++) {
            images.innerHTML += "<img src='"+ json[i]+ "'/>";
            console.log(json[i]);
        }
    };
});