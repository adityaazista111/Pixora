# Deep Research & Technical Architecture: AI-Powered Visual Intelligence, Image Search, Similarity Retrieval & Multimodal RAG Platform

## 1. Role & Research Expectations

Act as a Principal AI Architect, Computer Vision Research Scientist, Multimodal RAG Engineer, and Senior Backend Systems Engineer.

I want you to conduct deep technical research and propose a production-ready architecture for a new AI-powered visual intelligence platform.

Do not give me a generic overview of image search, embeddings, or computer vision.

I want you to investigate how leading products such as Pinterest, Google Lens, Google Photos, Gemini Vision, and modern multimodal search engines work internally (to the extent publicly documented), identify the algorithms and architectural patterns behind them, and determine how we can build an open-source, self-hosted alternative.

You must research actual models, GitHub repositories, research papers, benchmarks, inference requirements, APIs, and deployment strategies.

Prioritize:
- Open-source and commercially usable models.
- Self-hosted inference.
- GPU-efficient architecture.
- High-quality image understanding and retrieval.
- Large-scale image databases.
- Satellite imagery and geospatial intelligence.
- Easy integration with existing RAG systems.
- Independent deployment as a standalone service.

Clearly distinguish between verified facts, technical assumptions, and your own recommendations.

---

# 2. My Core Product Vision

I want to build an independent AI-powered image intelligence engine that can:

1. Search millions of images using natural language.
2. Find images based on objects, scenes, activities, locations, and visual characteristics.
3. Find visually similar images using an uploaded reference image.
4. Automatically understand and generate rich metadata for every image.
5. Generate detailed image descriptions similar to Gemini Vision.
6. Extract and index images embedded inside documents.
7. Understand satellite imagery, aerial imagery, GeoTIFFs, and regular photographs.
8. Connect image search with a document-based RAG chatbot.
9. Work independently as a standalone product.
10. Expose APIs and SDKs so it can be integrated into any website, web application, or software.

The platform should have two deployment modes:

**A. Standalone Visual Intelligence Platform**

An independent application where users upload images or entire image datasets, organize them, search them, filter them, explore similar images, and generate descriptions and metadata.

**B. Embedded Multimodal RAG Module**

A modular service that can integrate with my existing RAG chatbot.

The chatbot should retrieve relevant documents AND the images associated with those documents.

Both applications must use the same underlying image intelligence engine, database architecture, embedding pipeline, and APIs.

---

# 3. Core Feature 1: Natural Language Image Search

I want users to search an entire image database using normal human language.

Examples:

**Keyword-based search**
- Show me all harbour images.
- Find all images containing volleyball.
- Show me images of ships.
- Find all images of airports.
- Show me images of buildings and roads.

**Scene-based search**
- Find images showing ships near the coastline.
- Show me harbours surrounded by urban infrastructure.
- Find images containing multiple ships anchored near a port.
- Show me aerial images of stadiums surrounded by buildings.
- Find images of vehicles moving along highways.

**Contextual search**
- Find images showing possible naval infrastructure.
- Show me images where a ship is approaching a harbour.
- Find images containing large vessels near coastal installations.
- Find images showing industrial infrastructure near water bodies.

The system should understand the meaning of the query rather than simply matching filenames or manually assigned tags.

Research and recommend approaches involving:

- CLIP embeddings.
- SigLIP and SigLIP 2.
- OpenCLIP.
- Vision-language models.
- Image-text cross-encoders.
- Object detection.
- Scene classification.
- OCR.
- Image captioning.
- Semantic search.
- Hybrid retrieval.
- Late-interaction retrieval.
- Query expansion and reranking.

Explain which approaches are complementary and which are alternatives.

**Important:** I want to understand whether a combination of multiple models can produce significantly better results than relying on one embedding model.

---

# 4. Core Feature 2: Pinterest-Style Image Discovery

This is one of the most important parts of the project.

Research how Pinterest's visual discovery and recommendation architecture works.

Investigate publicly available information about:

- Pinterest visual search.
- Related Pins.
- Image embeddings.
- Visual similarity.
- Object-level embeddings.
- Image segmentation.
- Region-based image matching.
- Personalized visual recommendations.
- Candidate retrieval and ranking.
- Two-stage and multi-stage retrieval architectures.
- Approximate nearest-neighbour search.
- Visual recommendations based on an image rather than a text query.

I want to implement similar functionality.

### Required functionality

**A. Search using an uploaded image**

A user uploads an image of a ship.

The system should return:
- Visually similar ships.
- Images of the same or similar vessel.
- Similar vessel types.
- Images containing similar maritime scenes.
- Related harbour and coastal imagery.

**B. Find similar images**

Given one image from the database, return the top 20, 50, or 100 visually similar images.

**C. Object-level similarity**

Suppose an image contains a ship, harbour, water, buildings, and vehicles.

If a user selects only the ship, return images with similar ships even when the surrounding environments differ.

**D. Scene similarity**

Find images that have similar environments, layouts, and compositions, even if the objects are different.

**E. Duplicate and near-duplicate detection**

Identify:
- Exact duplicate images.
- Resized copies.
- Compressed copies.
- Cropped versions.
- Slightly modified versions.
- Similar satellite captures.

Explain how to combine global embeddings, local-region embeddings, perceptual hashing, and object embeddings.

Recommend the best architecture for each.

---

# 5. Core Feature 3: AI Image Understanding and Metadata Generation

I want an automated image intelligence pipeline.

When an image enters the database, the system should understand it and generate structured metadata.

I want something comparable to uploading an image into Gemini and asking it to explain everything visible.

Research how Gemini's vision-language capabilities work at a conceptual level and identify open-source alternatives.

### For regular images

Generate:

1. Short title.
2. One-paragraph summary.
3. Detailed visual description.
4. Objects detected.
5. Object counts where reliable.
6. Scene classification.
7. Activities and actions.
8. People, vehicles, buildings, infrastructure, and other relevant entities.
9. Spatial relationships between objects.
10. Foreground, middle ground, and background descriptions.
11. Colours and visual characteristics.
12. Visible text using OCR.
13. Image category.
14. Search keywords.
15. Semantic tags.
16. Confidence scores.
17. AI-generated structured JSON metadata.

Example:

Input: An aerial photograph of a cricket stadium.

Expected description:

"An oblique aerial photograph of a large cricket stadium surrounded by dense urban infrastructure. The stadium has a circular seating arrangement, a prominent roof structure, a green playing field, and several floodlight towers. An elevated metro corridor passes behind the stadium, while residential and commercial buildings extend into the background."

The model should also answer questions such as:

- Are there buildings in this image?
- How many ships are visible?
- Is there a road near the harbour?
- What infrastructure is visible?
- Are there vehicles?
- What is present in the background?
- Is there a stadium?
- Describe the spatial relationship between the objects.

### For satellite and aerial images

This requires a separate and much more specialized investigation.

The platform must support:

- GeoTIFF.
- TIFF.
- JPEG.
- PNG.
- JPEG2000.
- Multispectral imagery where applicable.
- Panchromatic imagery.
- RGB satellite imagery.
- SAR imagery, if technically feasible.
- High-resolution aerial imagery.
- Oblique aerial photographs.

Investigate how to extract and preserve:

- CRS / coordinate reference system.
- Geographic coordinates.
- Bounding boxes.
- Acquisition date.
- Sensor information.
- Spatial resolution / GSD.
- Band information.
- Raster dimensions.
- NoData values.
- Georeferencing information.
- Satellite/platform information.
- Cloud coverage, if available or inferable.
- Image footprint.

Explain how to distinguish actual metadata extracted from the GeoTIFF from information inferred by an AI model.

**Critical requirement:** Never let the vision model hallucinate geographical coordinates, satellite names, acquisition dates, or sensor specifications.

### Satellite-specific visual understanding

Research models and approaches for:

- Ship detection.
- Aircraft detection.
- Vehicle detection.
- Building detection.
- Road extraction.
- Harbour detection.
- Airport detection.
- Port infrastructure detection.
- Stadium detection.
- Land-use classification.
- Land-cover classification.
- Water-body detection.
- Change detection.
- Object counting.
- Scene classification.

Also investigate whether we can use models trained specifically on remote sensing datasets instead of general-purpose computer vision models.

---

# 6. Core Feature 4: Vision-Language Models (VLMs)

This is a critical research area.

I want to identify the best open-source vision-language models that can run on our own GPU infrastructure.

Research and compare:

- Qwen2.5-VL.
- Qwen3-VL.
- InternVL.
- MiniCPM-V.
- LLaVA.
- LLaVA-NeXT.
- Florence-2.
- PaliGemma.
- Molmo.
- Idefics.
- SmolVLM.
- Other relevant models released or updated by November 2026.

Do not blindly recommend every model. Evaluate actual suitability.

For each model provide:

| Parameter | Required information |
|---|---|
| Model | Exact model name and version |
| Architecture | VLM, encoder-decoder, etc. |
| Parameters | Model size |
| License | Commercial usage restrictions |
| Image understanding | General capability |
| Image resolution | Supported resolution and handling |
| OCR | Quality and support |
| Object recognition | Capability |
| Spatial reasoning | Capability and limitations |
| Image description | Quality |
| Satellite imagery | Relevant training/evaluation evidence |
| VRAM | Approximate inference requirements |
| Quantization | Supported quantization options |
| Inference | vLLM, Transformers, SGLang, llama.cpp, etc. |
| Performance | Relevant benchmark results |
| Recommendation | Where it fits in our architecture |

I specifically want recommendations for:

1. Best model for detailed image descriptions.
2. Best model for structured JSON metadata generation.
3. Best model for spatial reasoning and visual question answering.
4. Best model for high-resolution images.
5. Best model for satellite imagery.
6. Best lightweight model for bulk processing.
7. Best model for production inference.

Investigate whether one model can handle most of these tasks or whether we should build a multi-model pipeline.

---

# 7. Core Feature 5: Image Embedding and Vector Search

Research the best image embedding models and retrieval architecture.

Compare:

- CLIP.
- OpenCLIP.
- SigLIP.
- SigLIP 2.
- DINOv2.
- DINOv3, if available.
- EVA-CLIP.
- Remote-sensing-specific embedding models.
- Any newer relevant alternatives.

Explain the difference between:

- Text embeddings.
- Image embeddings.
- Joint image-text embeddings.
- Global image embeddings.
- Local patch embeddings.
- Object-level embeddings.

I want to support:

1. Text-to-image retrieval.
2. Image-to-image retrieval.
3. Image-to-text retrieval.
4. Object-level image retrieval.
5. Scene-level image retrieval.
6. Satellite image retrieval.

Evaluate:

- FAISS.
- Qdrant.
- Milvus.
- Weaviate.
- pgvector.
- Elasticsearch/OpenSearch vector search.

Compare their scalability, indexing speed, filtering, hybrid search, metadata management, and operational complexity.

Recommend the best vector database architecture for a system that could eventually contain millions of images and multiple embeddings per image.

---

# 8. Core Feature 6: Document Image Extraction and Multimodal RAG

This is where the platform must integrate with my existing RAG chatbot.

My RAG system already processes documents and extracts textual information.

I want to extend it so it also understands images inside those documents.

Example user query:

"Show me all documents and images related to PNS Ghazi."

Expected result:

1. Relevant documents.
2. Images directly related to PNS Ghazi.
3. Images containing the ship.
4. Images embedded inside relevant PDFs.
5. Images extracted from reports.
6. Images that mention the ship in their captions or surrounding text.
7. Relevant image descriptions.
8. Page numbers and source document references.

Another example:

"Find all documents containing images of ships near a harbour."

The system should search both document text and visual content.

Investigate:

- PDF image extraction.
- DOCX image extraction.
- PPTX image extraction.
- Excel image extraction, where applicable.
- Scanned documents.
- OCR.
- Image-caption association.
- Figure and table extraction.
- Document layout understanding.
- Cross-modal retrieval.
- Image-to-document relationships.
- Parent-child retrieval.
- Multimodal RAG.
- Citation and provenance tracking.

Investigate tools such as:

- Docling.
- MinerU.
- Unstructured.
- PyMuPDF.
- Apache Tika.
- PaddleOCR.
- Surya.
- Marker.
- Other relevant document-processing frameworks.

Design a system in which each extracted image retains:

- Original document ID.
- File name.
- Page number.
- Figure number.
- Original location in the document.
- Surrounding text.
- Caption.
- Image description.
- Image embedding.
- Object metadata.
- Source reference.

The chatbot must be able to retrieve both text chunks and images and present them together with accurate citations.

**Important:** The image engine must also work without the RAG chatbot. RAG should be one consumer of the service, not a dependency of the entire architecture.

---

# 9. Core Feature 7: Object Detection, Segmentation and Visual Filtering

I want users to filter an image database based on objects and their properties.

Example:

- Show images containing at least 3 ships.
- Show images containing buildings and roads.
- Find images with aircraft.
- Show images where ships occupy more than 20% of the image.
- Find images with large vessels near the coastline.
- Find images containing a volleyball court.
- Show images containing ships larger than a particular visual size.

Research:

- YOLO models.
- RT-DETR.
- Grounding DINO.
- OWLv2.
- Florence-2.
- SAM 2.
- SAM 3, if available.
- Grounded segmentation.
- Open-vocabulary object detection.
- Instance segmentation.
- Object tracking.
- Visual grounding.

Explain how to combine detection, segmentation, and VLM reasoning.

I want to support both predefined object classes and open-vocabulary queries.

For example, users should not need to manually define every possible object category before searching.

---

# 10. Core Feature 8: GeoTIFF and Large Satellite Image Processing

This deserves a dedicated technical architecture.

Satellite images can be extremely large. Processing an entire high-resolution raster as one image may be impractical.

Research the best methods for:

- Raster tiling.
- Sliding-window inference.
- Overlapping tiles.
- Image pyramids.
- Multiscale embeddings.
- Patch embeddings.
- Spatial indexing.
- Tile-level object detection.
- Full-scene metadata.
- Region-level descriptions.
- Geospatial vector indexing.

Investigate:

- GDAL.
- Rasterio.
- Rio-tiler.
- TiTiler.
- COG (Cloud Optimized GeoTIFF).
- GeoParquet.
- PostGIS.
- STAC.
- TorchGeo.
- Raster Vision.

I want to search both the full image and specific regions inside it.

Example:

A satellite image covers a large harbour.

The system should be able to:
- Understand the full harbour scene.
- Identify individual ships.
- Generate embeddings for individual tiles.
- Return the exact region containing a detected ship.
- Map the detection back to geographic coordinates.
- Display a bounding box or polygon over the original raster.

Explain how to maintain accurate transformations between pixel coordinates and geographic coordinates.

Also investigate whether image pyramids and multiresolution indexing can improve retrieval performance.

---

# 11. Core Feature 9: Search and Filtering Interface

Design a modern image-discovery interface inspired by Pinterest and Google Photos.

Required features:

- Search bar supporting natural language.
- Image upload for reverse image search.
- Pinterest-style masonry grid.
- Similar images.
- Image details panel.
- Full-screen image viewer.
- Object detection overlays.
- Bounding boxes.
- Segmentation masks.
- Metadata panel.
- AI-generated descriptions.
- Filters.
- Sorting.
- Collections.
- Folders.
- Tags.
- Bulk upload.
- Bulk metadata generation.
- Bulk indexing.
- Export.
- API access.

Possible filters:

| Category | Filters |
|---|---|
| Image type | TIFF, GeoTIFF, JPEG, PNG, PDF-extracted |
| Objects | Ships, buildings, aircraft, roads, vehicles |
| Scene | Harbour, airport, coastline, stadium, urban |
| Geography | Country, region, coordinates, bounding box |
| Time | Acquisition date, upload date |
| Technical | Resolution, GSD, image dimensions |
| Metadata | Sensor, satellite, source |
| AI | Description, tags, detected objects |
| Similarity | Similarity score |

Suggest additional features that would make the platform genuinely useful.

---

# 12. Core Feature 10: API-First Architecture

The entire platform must be modular and reusable.

I want an independent backend service that can be integrated into:

- Existing RAG chatbots.
- React applications.
- Next.js applications.
- Vue applications.
- Enterprise software.
- Internal dashboards.
- Third-party applications.

Design REST APIs, and evaluate whether GraphQL or gRPC would provide meaningful benefits.

Propose endpoints such as:

POST /api/v1/images/upload

POST /api/v1/images/search

POST /api/v1/images/similar

POST /api/v1/images/describe

POST /api/v1/images/analyze

GET /api/v1/images/{image_id}

GET /api/v1/images/{image_id}/metadata

POST /api/v1/images/{image_id}/ask

POST /api/v1/images/bulk-index

POST /api/v1/search/hybrid

Include:

- Request schemas.
- Response schemas.
- Authentication.
- API keys.
- Multi-tenancy.
- Pagination.
- Async processing.
- Job tracking.
- Webhooks.
- Rate limiting.
- Error handling.
- Versioning.

Also recommend a Python SDK and a simple JavaScript/TypeScript SDK.

---

# 13. Core Feature 11: Recommended Technology Stack

Recommend a production-ready stack.

Consider:

**Backend**
- Python.
- FastAPI.
- Pydantic.
- Async processing.

**Computer Vision**
- PyTorch.
- Transformers.
- OpenCV.
- TorchVision.
- Ultralytics, subject to license evaluation.
- Other suitable frameworks.

**Image processing**
- GDAL.
- Rasterio.
- Pillow.
- OpenCV.
- libvips.

**Vector database**
- Qdrant / Milvus / FAISS / pgvector.

**Metadata database**
- PostgreSQL.
- PostGIS.

**Object storage**
- MinIO.
- S3-compatible storage.

**Queue**
- Redis.
- Celery.
- RabbitMQ.
- Kafka, if justified.

**Frontend**
- Next.js.
- React.
- Tailwind CSS.

**Deployment**
- Docker.
- Docker Compose.
- Kubernetes, if justified.
- GPU inference servers.

Do not simply accept this stack. Evaluate alternatives and justify the final recommendation.

---

# 14. Core Feature 12: GPU Infrastructure and Performance

Assume our primary available GPU environment includes:

**NVIDIA A100 40GB GPU**

We also have access to a high-memory Linux server.

Design the inference architecture around this environment.

Estimate:

- VRAM consumption.
- Model loading requirements.
- Concurrent inference.
- Batch processing.
- Image preprocessing.
- Embedding throughput.
- Metadata generation throughput.
- Vector indexing speed.
- Storage requirements.

Give practical estimates for:

- 10,000 images.
- 100,000 images.
- 1 million images.
- 10 million images.

Compare the computational costs of:

1. Embedding generation.
2. Object detection.
3. Image captioning.
4. Detailed VLM analysis.
5. High-resolution satellite image processing.

Explain how to avoid running expensive VLM inference every time a user searches.

I prefer a design where:
- Heavy analysis happens during ingestion.
- Metadata and embeddings are stored.
- Search happens primarily through fast retrieval.
- Expensive models are invoked only when required.
- Frequently accessed results can be cached.

Discuss batching, quantization, model sharing, GPU scheduling, asynchronous workers, and inference optimization.

---

# 15. Research How the Leading Products Work

Conduct a dedicated competitive and technical analysis.

Investigate:

**Pinterest**
- Visual search.
- Related Pins.
- Object-level matching.
- Candidate generation.
- Ranking.
- Image embeddings.
- Recommendation systems.

**Google Lens**
- Visual recognition.
- Image retrieval.
- Object identification.
- Text-image search.

**Google Photos**
- Natural language photo search.
- Scene understanding.
- Semantic indexing.

**Google Gemini**
- Image understanding.
- Visual question answering.
- Structured descriptions.
- Spatial reasoning.
- Multimodal reasoning.

**Commercial satellite intelligence platforms**
- Satellite image search.
- Geospatial indexing.
- Object detection.
- Change detection.

For each, identify publicly documented technologies and architectural patterns.

Do not invent proprietary internal implementation details.

Then explain which concepts we can reproduce using open-source tools.

---

# 16. Additional Innovative Features: Think Beyond My Ideas

I do not want you to restrict your research to the features I have described.

Suggest additional features that could make this platform a serious visual intelligence product.

Consider:

1. Automatic visual clustering.
2. Image collections generated by AI.
3. Image relationship graphs.
4. Entity-based visual search.
5. Image timeline.
6. Satellite image change detection.
7. Same-object tracking across multiple satellite captures.
8. Automatic identification of recurring objects.
9. Natural language image filtering.
10. Visual anomaly detection.
11. Image similarity recommendations.
12. Cross-document image relationships.
13. Image provenance and source tracing.
14. Geospatial visual search.
15. Automatic image deduplication.
16. AI-generated reports from selected images.
17. Search using partial screenshots or cropped images.
18. Search using a combination of text and reference images.
19. Interactive object selection.
20. Search by visual attributes such as colour, shape, size, orientation, and composition.

For each idea, explain its usefulness, technical complexity, and implementation priority.

Also suggest features I may not have considered.

---

# 17. Required Final Deliverables

I expect the final research report to contain the following sections.

### Deliverable 1: Executive Summary

Explain the product, its possibilities, and the best technical direction.

### Deliverable 2: Competitive Research

Pinterest, Google Lens, Google Photos, Gemini, and relevant geospatial platforms.

### Deliverable 3: Model Comparison

Detailed comparison of image encoders, VLMs, object detectors, segmentation models, OCR, and satellite-specific models.

### Deliverable 4: Recommended Model Combinations

Recommend the exact models for:
- General images.
- Satellite images.
- Image embeddings.
- Object detection.
- Image descriptions.
- OCR.
- Similarity search.
- Reranking.

Explain why each model is selected.

### Deliverable 5: Complete System Architecture

Provide a detailed architecture diagram showing:

Image Upload
→ Image Processing
→ Metadata Extraction
→ Image Tiling (where required)
→ AI Analysis
→ Object Detection
→ Image Embedding
→ Vector Indexing
→ Metadata Database
→ Search Engine
→ API Layer
→ Standalone UI / RAG Integration

Include the asynchronous processing architecture and GPU inference services.

### Deliverable 6: Database Design

Provide suggested PostgreSQL tables and schemas for:
- Images.
- Image versions.
- Image metadata.
- Image descriptions.
- Detected objects.
- Image embeddings.
- Image regions/tiles.
- Document references.
- Image-document relationships.
- Geospatial metadata.
- Processing jobs.

Explain which information belongs in PostgreSQL, PostGIS, vector databases, and object storage.

### Deliverable 7: Search Architecture

Explain the complete search pipeline for:
- Text-to-image.
- Image-to-image.
- Object-level.
- Scene-level.
- Metadata filtering.
- Geospatial search.
- Hybrid document and image retrieval.

Include candidate retrieval, filtering, reranking, and result ranking.

### Deliverable 8: API Specification

Give actual endpoint designs, JSON request/response examples, and integration workflows.

### Deliverable 9: GPU and Scalability Analysis

Give practical resource estimates for the A100 40GB environment and large datasets.

### Deliverable 10: Implementation Roadmap

Break implementation into phases:

**Phase 1:** Core image ingestion and indexing.

**Phase 2:** Natural language image search.

**Phase 3:** Image-to-image similarity and Pinterest-style discovery.

**Phase 4:** AI image descriptions and structured metadata.

**Phase 5:** Object detection and segmentation.

**Phase 6:** GeoTIFF and satellite intelligence.

**Phase 7:** Document extraction and multimodal RAG integration.

**Phase 8:** Production APIs, UI, SDKs, and scaling.

For every phase include:
- Objectives.
- Tasks.
- Recommended models.
- Libraries.
- Dependencies.
- Expected output.
- Complexity.
- Testing strategy.
- Acceptance criteria.

### Deliverable 11: MVP Recommendation

Tell me exactly what I should build first.

I do not want to spend months building everything simultaneously.

Recommend the smallest useful version that demonstrates the core value and can later evolve into the complete platform.

### Deliverable 12: GitHub Repositories and Research Resources

Provide actual links to:
- Model repositories.
- Official documentation.
- GitHub implementations.
- Research papers.
- Benchmark datasets.
- Example applications.
- Relevant open-source projects.

Verify that the repositories exist and check their current maintenance status.

### Deliverable 13: Final Technical Recommendation

Conclude with:

1. The recommended overall architecture.
2. The exact initial model stack.
3. The recommended vector database.
4. The recommended metadata database.
5. The recommended image-processing pipeline.
6. The recommended VLM.
7. The recommended satellite imagery pipeline.
8. The recommended API design.
9. The estimated GPU requirements.
10. The first 30 days of development tasks.

---

# 18. Important Research Rules

Follow these rules throughout the research:

1. Research information available as of November 2026.
2. Prefer official documentation, original research papers, and GitHub repositories.
3. Provide citations and direct links for technical claims.
4. Check the actual model license, especially commercial usage rights.
5. Do not recommend models solely because they are popular.
6. Distinguish general-purpose vision models from remote-sensing-specific models.
7. Do not assume general VLMs can reliably count objects or understand precise spatial relationships.
8. Do not assume one embedding model is optimal for every image type.
9. Do not confuse image captioning with image retrieval.
10. Do not confuse object detection with semantic scene understanding.
11. Do not recommend running expensive VLM inference for every search request.
12. Consider storage, compute, indexing, and inference costs.
13. Evaluate model performance using appropriate benchmarks.
14. Identify limitations and failure cases.
15. Prioritize practical implementation over theoretical possibilities.

**Most importantly: I want a technically grounded, implementation-oriented research report, not a list of AI models.**

Challenge my assumptions, suggest better approaches, and tell me where my proposed architecture could fail.

The end goal is to create a reusable, self-hosted visual intelligence engine that can independently power image discovery applications and also become a first-class multimodal component of my existing RAG chatbot.