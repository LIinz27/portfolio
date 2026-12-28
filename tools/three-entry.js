// Potongan Three.js yang dipakai kanvas topologi (di-tree-shake esbuild).
// Dipakai oleh tools/build-vendor.sh → assets/vendor/three.topo.min.js
export {
  WebGLRenderer, Scene, PerspectiveCamera, Group, Color,
  SphereGeometry, BoxGeometry, RingGeometry,
  MeshBasicMaterial, Mesh, DoubleSide,
  Vector3, QuadraticBezierCurve3,
  BufferGeometry, LineBasicMaterial, Line, BufferAttribute,
  Points, PointsMaterial, MathUtils
} from 'three';
