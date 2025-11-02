DROP TABLE IF EXISTS `projects_channels`;
CREATE TABLE `projects_channels` (
  `id` INT PRIMARY KEY AUTO_INCREMENT COMMENT 'Mã tự tăng',
  `project_short_name` VARCHAR(20) NOT NULL COMMENT 'Tên viết tắt của chương trình',
  `channel_id_from_youtube` VARCHAR(100) NOT NULL COMMENT 'ID định danh kênh của Youtube trả về',
  `project_name` VARCHAR(100) NOT NULL COMMENT 'Tên chương trình',
  `is_deleted` TINYINT NOT NULL DEFAULT 0 COMMENT 'Trạng thái xoá bản ghi (0: Chưa xoá, 1: Đã xoá)',
  `date_created` DATETIME NOT NULL DEFAULT (now()) COMMENT 'Thời điểm tạo bản ghi',
  `date_modified` DATETIME NOT NULL DEFAULT (now()) COMMENT 'Thời điểm chỉnh sửa bản ghi mới nhất, tạo trigger on update'
);

DROP TABLE IF EXISTS `projects`;
CREATE TABLE `projects` (
  `project_id` SMALLINT UNSIGNED PRIMARY KEY AUTO_INCREMENT COMMENT 'ID định danh chương trình',
  `name` VARCHAR(100) NOT NULL COMMENT 'Tên chương trình',
  `short_name` VARCHAR(20) NOT NULL COMMENT 'Tên viết tắt của chương trình',
  `description` VARCHAR(500) NOT NULL COMMENT 'Mô tả chương trình',
  `is_deleted` TINYINT NOT NULL DEFAULT 0 COMMENT 'Trạng thái xoá bản ghi (0: Chưa xoá, 1: Đã xoá)',
  `date_created` DATETIME NOT NULL DEFAULT (now()) COMMENT 'Thời điểm tạo bản ghi',
  `date_modified` DATETIME NOT NULL DEFAULT (now()) COMMENT 'Thời điểm chỉnh sửa bản ghi mới nhất, tạo trigger on update'
);

DROP TABLE IF EXISTS `channel_statistics`;
CREATE TABLE `channel_statistics` (
  `id` BIGINT PRIMARY KEY AUTO_INCREMENT COMMENT 'Mã định danh khoá chính, mã tự tăng',
  `channel_id_from_youtube` VARCHAR(100) NOT NULL COMMENT 'ID định danh kênh của Youtube trả về',
  `total_subcribers` INT NOT NULL DEFAULT -1 COMMENT 'Số lượng người đăng ký tại thời điểm tạo bản ghi',
  `total_viewed_channel` BIGINT NOT NULL DEFAULT -1 COMMENT 'Tổng lượt xem kênh tại thời điểm tạo bản ghi',
  `total_videos` INT NOT NULL DEFAULT -1 COMMENT 'Tổng số lượng video được upload của kênh tại thời điểm tạo bản ghi',
  `is_deleted` TINYINT NOT NULL DEFAULT 0 COMMENT 'Trạng thái xoá bản ghi (0: Chưa xoá, 1: Đã xoá)',
  `date_created` DATETIME NOT NULL DEFAULT (now()) COMMENT 'Thời điểm tạo bản ghi',
  `date_modified` DATETIME NOT NULL DEFAULT (now()) COMMENT 'Thời điểm chỉnh sửa bản ghi mới nhất, tạo trigger on update'
);

DROP TABLE IF EXISTS `channels`;
CREATE TABLE `channels` (
  `id` INT PRIMARY KEY AUTO_INCREMENT COMMENT 'ID định danh kênh, mã tự tăng',
  `channel_id_from_youtube` VARCHAR(100) NOT NULL COMMENT 'ID định danh kênh của Youtube trả về',
  `playlist_id_upload` VARCHAR(100) NOT NULL COMMENT 'Playlist ID ảo, chứa danh sách video được upload bởi `channel`',
  `name` VARCHAR(100) NOT NULL COMMENT 'Tên kênh',
  `handle` VARCHAR(50) NOT NULL COMMENT 'Tên customer/user name/handle của kênh, thường ở dạng @user_name',
  `description` VARCHAR(1000) NOT NULL DEFAULT '-1' COMMENT 'Mô tả kênh',
  `channel_url` VARCHAR(500) NOT NULL COMMENT 'URL dẫn đến kênh',
  `avatar_url` VARCHAR(500) NOT NULL COMMENT 'URL của avatar, lấy link mặc định',
  `channel_created_date` DATETIME NOT NULL COMMENT 'Ngày tạo kênh',
  `is_deleted` TINYINT NOT NULL DEFAULT 0 COMMENT 'Trạng thái xoá bản ghi (0: Chưa xoá, 1: Đã xoá)',
  `date_created` DATETIME NOT NULL DEFAULT (now()) COMMENT 'Thời điểm tạo bản ghi',
  `date_modified` DATETIME NOT NULL DEFAULT (now()) COMMENT 'Thời điểm chỉnh sửa bản ghi mới nhất, tạo trigger on update'
);

DROP TABLE IF EXISTS `playlists_videos`;
CREATE TABLE `playlists_videos` (
  `id` INT PRIMARY KEY AUTO_INCREMENT COMMENT 'Mã tự tăng',
  `playlist_id_from_youtube` VARCHAR(100) UNIQUE NOT NULL COMMENT 'ID của video lấy từ nền tảng (Youtube,...)',
  `video_id_from_youtube` VARCHAR(11) NOT NULL COMMENT 'ID của video lấy từ nền tảng (Youtube,...)',
  `is_deleted` TINYINT NOT NULL DEFAULT 0 COMMENT 'Trạng thái xoá bản ghi (0: Chưa xoá, 1: Đã xoá)',
  `date_created` DATETIME NOT NULL DEFAULT (now()) COMMENT 'Thời điểm tạo bản ghi',
  `date_modified` DATETIME NOT NULL DEFAULT (now()) COMMENT 'Thời điểm chỉnh sửa bản ghi mới nhất, tạo trigger on update'
);

DROP TABLE IF EXISTS `playlist_statistics`;
CREATE TABLE `playlist_statistics` (
  `id` BIGINT PRIMARY KEY AUTO_INCREMENT COMMENT 'Mã định danh khoá chính, mã tự tăng',
  `playlist_id_from_youtube` VARCHAR(100) NOT NULL COMMENT 'ID định danh playlist của Youtube trả về',
  `total_videos` INT NOT NULL DEFAULT -1 COMMENT 'Tổng số lượng video được thêm vào playlist',
  `is_deleted` TINYINT NOT NULL DEFAULT 0 COMMENT 'Trạng thái xoá bản ghi (0: Chưa xoá, 1: Đã xoá)',
  `date_created` DATETIME NOT NULL DEFAULT (now()) COMMENT 'Thời điểm tạo bản ghi',
  `date_modified` DATETIME NOT NULL DEFAULT (now()) COMMENT 'Thời điểm chỉnh sửa bản ghi mới nhất, tạo trigger on update'
);

DROP TABLE IF EXISTS `playlists`;
CREATE TABLE `playlists` (
  `id` INT PRIMARY KEY AUTO_INCREMENT COMMENT 'ID định danh playlist',
  `playlist_id_from_youtube` VARCHAR(100) NOT NULL COMMENT 'ID định danh playlist lấy từ nền tảng (Youtube,...)',
  `channel_id_from_youtube` VARCHAR(100) NOT NULL COMMENT 'ID định danh kênh tạo playlist',
  `name` VARCHAR(100) NOT NULL COMMENT 'Tên playlist',
  `description` VARCHAR(5000) NOT NULL DEFAULT '-1' COMMENT 'Mô tả playlist',
  `playlist_url` VARCHAR(500) NOT NULL COMMENT 'URL dẫn đến playlist',
  `thumbnails_url` VARCHAR(500) NOT NULL DEFAULT '-1' COMMENT 'URL của ảnh bìa playlist, lấy link mặc định',
  `playlist_date_created` DATETIME NOT NULL COMMENT 'Thời điểm tạo playlist',
  `is_deleted` TINYINT NOT NULL DEFAULT 0 COMMENT 'Trạng thái xoá bản ghi (0: Chưa xoá, 1: Đã xoá)',
  `date_created` DATETIME NOT NULL DEFAULT (now()) COMMENT 'Thời điểm tạo bản ghi',
  `date_modified` DATETIME NOT NULL DEFAULT (now()) COMMENT 'Thời điểm chỉnh sửa bản ghi mới nhất, tạo trigger on update'
);

DROP TABLE IF EXISTS `video_statistics`;
CREATE TABLE `video_statistics` (
  `id` BIGINT PRIMARY KEY AUTO_INCREMENT COMMENT 'Mã định danh khoá chính, mã tự tăng',
  `video_id_from_youtube` VARCHAR(11) NOT NULL COMMENT 'ID của video lấy từ nền tảng (Youtube,...)',
  `total_views` INT NOT NULL DEFAULT -1 COMMENT 'Tổng lượt xem video tại thời điểm tạo bản ghi',
  `total_likes` INT NOT NULL DEFAULT -1 COMMENT 'Tổng lượt like video tại thời điểm tạo bản ghi',
  `total_dislikes` INT NOT NULL DEFAULT -1 COMMENT 'Tổng lượt dislike video tại thời điểm tạo bản ghi',
  `total_comments` INT NOT NULL DEFAULT -1 COMMENT 'Tổng lượt bình luận của video tại thời điểm tạo bản ghi',
  `total_favorites` INT NOT NULL DEFAULT -1 COMMENT 'Tổng lượt tương tác favorite với video tại thời điểm tạo bản ghi',
  `is_deleted` TINYINT NOT NULL DEFAULT 0 COMMENT 'Trạng thái xoá bản ghi (0: Chưa xoá, 1: Đã xoá)',
  `date_created` DATETIME NOT NULL DEFAULT (now()) COMMENT 'Thời điểm tạo bản ghi',
  `date_modified` DATETIME NOT NULL DEFAULT (now()) COMMENT 'Thời điểm chỉnh sửa bản ghi mới nhất, tạo trigger on update'
);

DROP TABLE IF EXISTS `videos`;
CREATE TABLE `videos` (
  `video_id` INT PRIMARY KEY AUTO_INCREMENT COMMENT 'ID định danh video',
  `video_id_from_youtube` VARCHAR(11) UNIQUE NOT NULL COMMENT 'ID của video lấy từ nền tảng (Youtube,...)',
  `channel_id_from_youtube` INT NOT NULL COMMENT 'ID định danh kênh mà video thuộc về',
  `name` VARCHAR(100) NOT NULL COMMENT 'Tên video',
  `description` VARCHAR(5000) NOT NULL COMMENT 'Mô tả video',
  `video_url` VARCHAR(500) NOT NULL COMMENT 'URL dẫn đến video',
  `thumbnails_url` VARCHAR(500) NOT NULL COMMENT 'URL của ảnh bìa của video, lấy link mặc định',
  `duration` VARCHAR(10) NOT NULL COMMENT 'Thời lượng video (Định dạng thời lượng video theo chuẩn ISO 8601 Duration)',
  `date_published` DATETIME NOT NULL COMMENT 'Thời điểm video được publish',
  `is_deleted` TINYINT NOT NULL DEFAULT 0 COMMENT 'Trạng thái xoá bản ghi (0: Chưa xoá, 1: Đã xoá)',
  `date_created` DATETIME NOT NULL DEFAULT (now()) COMMENT 'Thời điểm tạo bản ghi',
  `date_modified` DATETIME NOT NULL DEFAULT (now()) COMMENT 'Thời điểm chỉnh sửa bản ghi mới nhất, tạo trigger on update'
);

CREATE INDEX `idx_projects_channels_project_short_name` ON `projects_channels` (`project_short_name`);

CREATE INDEX `idx_projects_channels_channel_id_from_youtube` ON `projects_channels` (`channel_id_from_youtube`);

CREATE UNIQUE INDEX `uq_projects_channels` ON `projects_channels` (`project_short_name`, `channel_id_from_youtube`);

CREATE UNIQUE INDEX `uq_projects_short_name` ON `projects` (`short_name`);

CREATE INDEX `idx_channel_statistics_channel_id_from_youtube` ON `channel_statistics` (`channel_id_from_youtube`);

CREATE INDEX `idx_channel_statistics_channel_id_from_youtube_date_created` ON `channel_statistics` (`channel_id_from_youtube`, `date_created`);

CREATE UNIQUE INDEX `uq_channels_channel_id_from_youtube` ON `channels` (`channel_id_from_youtube`);

CREATE UNIQUE INDEX `uq_channels_playlist_id_upload` ON `channels` (`playlist_id_upload`);

CREATE UNIQUE INDEX `uq_channels_handle` ON `channels` (`handle`);

CREATE INDEX `idx_playlists_videos_playlist_id_from_youtube` ON `playlists_videos` (`playlist_id_from_youtube`);

CREATE INDEX `idx_playlists_videos_video_id_from_youtube` ON `playlists_videos` (`video_id_from_youtube`);

CREATE UNIQUE INDEX `uniq_playlist_video` ON `playlists_videos` (`playlist_id_from_youtube`, `video_id_from_youtube`);

CREATE INDEX `idx_playlist_statistics_playlist_id_from_youtube` ON `playlist_statistics` (`playlist_id_from_youtube`);

CREATE INDEX `idx_playlist_statistics_date_created` ON `playlist_statistics` (`date_created`);

CREATE INDEX `idx_playlist_statistics_playlist_id_from_youtube_date_created` ON `playlist_statistics` (`playlist_id_from_youtube`, `date_created`);

CREATE UNIQUE INDEX `uq_playlists_playlist_id_from_youtube` ON `playlists` (`playlist_id_from_youtube`);

CREATE INDEX `idx_playlists_channel_id_from_youtube` ON `playlists` (`channel_id_from_youtube`);

CREATE INDEX `idx_video_statistics_video_id_from_youtube` ON `video_statistics` (`video_id_from_youtube`);

CREATE INDEX `idx_video_statistics_date_created` ON `video_statistics` (`date_created`);

CREATE INDEX `idx_video_statistics_video_id_from_youtube_date_created` ON `video_statistics` (`video_id_from_youtube`, `date_created`);

CREATE INDEX `uq_videos_video_id_from_youtube` ON `videos` (`video_id_from_youtube`);

CREATE INDEX `idx_videos_channel_id_from_youtube` ON `videos` (`channel_id_from_youtube`);

ALTER TABLE `projects_channels` COMMENT = 'Bảng cầu nối giữa chương trình và kênh. Một dòng là một tổ hợp chương trình và kênh.';

ALTER TABLE `projects` COMMENT = 'Bảng danh sách các chương trình/Dự án thực hiện theo dõi. Một dòng là thông tin của một chương trình.';

ALTER TABLE `channel_statistics` COMMENT = 'Bảng lưu chỉ số tương tác của kênh theo ngày. Một dòng là thông tin của một kênh/ngày.';

ALTER TABLE `channels` COMMENT = 'Bảng danh sách các kênh có liên quan đến chương trình. Một dòng là thông tin của một kênh.';

ALTER TABLE `playlists_videos` COMMENT = 'Bảng cầu nối giữa playlists và videos. Một dòng là một tổ hợp quan hệ giữa playlist và video.';

ALTER TABLE `playlist_statistics` COMMENT = 'Bảng lưu chỉ số tương tác của playlist theo ngày. Một dòng là thông tin của một playlist/ngày.';

ALTER TABLE `playlists` COMMENT = 'Bảng danh sách các playlists thuộc một kênh. Một dòng là thông tin của một playlist.';

ALTER TABLE `video_statistics` COMMENT = 'Bảng lưu chỉ số tương tác của video (một ngày lấy dữ liệu 24 lần theo từng giờ). Một dòng là chỉ số tương tác của một video/ngày-giờ.';

ALTER TABLE `videos` COMMENT = 'Bảng danh sách các videos (bao gồm video do kênh upload và video thuộc playlist mà kênh tạo (video thuộc playlist không phân biệt kênh upload) . Một dòng là thông tin của một video.';

ALTER TABLE `projects_channels` ADD FOREIGN KEY (`project_name`) REFERENCES `projects` (`name`);

ALTER TABLE `projects_channels` ADD FOREIGN KEY (`project_short_name`) REFERENCES `projects` (`short_name`);

ALTER TABLE `projects_channels` ADD FOREIGN KEY (`channel_id_from_youtube`) REFERENCES `channels` (`channel_id_from_youtube`);

ALTER TABLE `channel_statistics` ADD FOREIGN KEY (`channel_id_from_youtube`) REFERENCES `channels` (`channel_id_from_youtube`);

ALTER TABLE `playlists_videos` ADD FOREIGN KEY (`playlist_id_from_youtube`) REFERENCES `playlists` (`playlist_id_from_youtube`);

ALTER TABLE `playlists_videos` ADD FOREIGN KEY (`video_id_from_youtube`) REFERENCES `videos` (`video_id_from_youtube`);

ALTER TABLE `playlist_statistics` ADD FOREIGN KEY (`playlist_id_from_youtube`) REFERENCES `playlists` (`playlist_id_from_youtube`);

ALTER TABLE `video_statistics` ADD FOREIGN KEY (`video_id_from_youtube`) REFERENCES `videos` (`video_id_from_youtube`);
